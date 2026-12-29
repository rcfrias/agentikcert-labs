#!/usr/bin/env python3
"""Revisión automática de los laboratorios de AgentikCert.

    python check.py fund-m1-l3     revisa un laboratorio
    python check.py --iniciados    revisa solo los laboratorios que ya empezaste
    python check.py --lista        muestra los laboratorios

No necesita API key ni conexión: revisa tus archivos y, en algunos laboratorios,
ejecuta tu código con un modelo simulado. No califica la calidad de tus conclusiones.
"""
import ast
import csv
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parent


# ---------- utilidades ----------

class Revision:
    """Junta los resultados de un laboratorio."""

    def __init__(self, carpeta):
        self.dir = carpeta
        self.items = []

    def pide(self, ok, si_bien, si_mal):
        self.items.append((bool(ok), si_bien if ok else si_mal))
        return bool(ok)

    def ruta(self, nombre):
        return self.dir / nombre

    def texto(self, nombre):
        """Contenido del archivo, o None (y lo anota) si falta o está vacío."""
        p = self.ruta(nombre)
        if not p.is_file():
            self.pide(False, "", f"Falta el archivo {nombre}")
            return None
        try:
            t = p.read_text(encoding="utf-8-sig")
        except UnicodeDecodeError:
            self.pide(False, "", f"{nombre} no está guardado en UTF-8")
            return None
        if not self.pide(t.strip(), f"{nombre} existe", f"{nombre} está vacío"):
            return None
        return t

    def json(self, nombre):
        t = self.texto(nombre)
        if t is None:
            return None
        try:
            return json.loads(t)
        except json.JSONDecodeError as e:
            self.pide(False, "", f"{nombre} no es JSON válido (línea {e.lineno}: {e.msg})")
            return None

    def jsonl(self, nombre):
        t = self.texto(nombre)
        if t is None:
            return None
        filas = []
        for n, linea in enumerate(t.splitlines(), 1):
            if not linea.strip():
                continue
            try:
                fila = json.loads(linea)
            except json.JSONDecodeError as e:
                self.pide(False, "", f"{nombre}, línea {n}: no es JSON válido ({e.msg})")
                return None
            if not isinstance(fila, dict):
                self.pide(False, "", f"{nombre}, línea {n}: debe ser un objeto JSON")
                return None
            filas.append(fila)
        return filas

    def csv(self, nombre, columnas):
        t = self.texto(nombre)
        if t is None:
            return None
        lector = csv.DictReader(t.splitlines())
        faltan = [c for c in columnas if c not in (lector.fieldnames or [])]
        if not self.pide(not faltan, f"{nombre} tiene las columnas pedidas",
                         f"{nombre}: faltan las columnas {', '.join(faltan)}"):
            return None
        return list(lector)

    def cantidad(self, filas, nombre, minimo, maximo=None):
        n = len(filas)
        rango = f"entre {minimo} y {maximo}" if maximo and maximo != minimo else (
            f"{minimo}" if maximo else f"al menos {minimo}")
        return self.pide(n >= minimo and (maximo is None or n <= maximo),
                         f"{nombre} tiene {n} registros",
                         f"{nombre} tiene {n} registros; se piden {rango}")

    def campos(self, filas, nombre, campos):
        malas = [i for i, f in enumerate(filas, 1) if any(c not in f for c in campos)]
        return self.pide(not malas, f"Todos los registros de {nombre} tienen {', '.join(campos)}",
                         f"{nombre}: a los registros {lista(malas)} les falta alguno de estos campos: "
                         f"{', '.join(campos)}")

    def unicos(self, filas, nombre, campo="id"):
        rep = [k for k, n in Counter(str(f.get(campo)) for f in filas).items() if n > 1]
        return self.pide(not rep, f"Los {campo} de {nombre} no se repiten",
                         f"{nombre}: {campo} repetidos: {lista(rep)}")

    def valores(self, filas, nombre, campo, permitidos):
        malos = sorted({str(f.get(campo)) for f in filas if f.get(campo) not in permitidos})
        return self.pide(not malos, f"{nombre}: todos los valores de {campo} son válidos",
                         f"{nombre}: valores de {campo} que no están en la lista: {lista(malos)}. "
                         f"Usa: {', '.join(permitidos)}")

    def secciones(self, texto, nombre, secciones):
        titulos = [normal(t) for t in re.findall(r"^#{1,6}\s+(.+?)\s*#*$", texto, re.M)]
        faltan = [s for s in secciones if not any(normal(s) in t for t in titulos)]
        self.pide(not faltan, f"{nombre} tiene todas las secciones",
                  f"{nombre}: faltan las secciones (títulos con #): {', '.join(faltan)}")
        vacias = [s for s in secciones if s not in faltan and not cuerpo(texto, s).strip()]
        if not faltan:
            self.pide(not vacias, f"{nombre}: ninguna sección está vacía",
                      f"{nombre}: secciones sin contenido: {', '.join(vacias)}")

    def palabras(self, texto, nombre, minimo, maximo=None):
        n = len(re.findall(r"\w+", texto))
        self.pide(n >= minimo and (maximo is None or n <= maximo),
                  f"{nombre} tiene una extensión adecuada ({n} palabras)",
                  f"{nombre} tiene {n} palabras; se piden "
                  + (f"entre {minimo} y {maximo}" if maximo else f"al menos {minimo}"))

    def sin_huecos(self, texto, nombre):
        """Marcas de la plantilla que quedaron sin llenar."""
        huecos = re.findall(r"<[A-ZÁÉÍÓÚa-záéíóú][^<>\n]{2,60}>", re.sub(r"```.*?```", "", texto, flags=re.S))
        huecos = [h for h in huecos if not re.match(r"<(br|https?:|/|!--)", h)]
        self.pide(not huecos, f"{nombre} no tiene huecos de la plantilla",
                  f"{nombre}: quedan huecos sin llenar: {lista(huecos)}")

    def prueba(self, script, descripcion, requisitos=()):
        """Ejecuta pruebas/<script> contra una copia de la carpeta, con módulos simulados."""
        faltan = [m for m in requisitos if not instalado(m)]
        if faltan:
            self.pide(False, "", f"Para probar tu código instala las dependencias: "
                                 f"pip install -r requirements.txt (falta {', '.join(faltan)})")
            return
        with tempfile.TemporaryDirectory() as tmp:
            copia = Path(tmp) / "lab"
            shutil.copytree(self.dir, copia, ignore=shutil.ignore_patterns("__pycache__", ".venv", ".env"))
            entorno = {**os.environ, "PYTHONPATH": os.pathsep.join(
                [str(RAIZ / "pruebas" / "simulados"), str(copia)]),
                "PYTHONIOENCODING": "utf-8", "PYTHONDONTWRITEBYTECODE": "1",
                "MODELO": "modelo-simulado", "MODEL_NAME": "modelo-simulado",
                "OPENAI_API_KEY": "simulada", "ANTHROPIC_API_KEY": "simulada"}
            try:
                r = subprocess.run([sys.executable, str(RAIZ / "pruebas" / script)], cwd=copia, env=entorno,
                                   capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
            except subprocess.TimeoutExpired:
                self.pide(False, "", f"{descripcion}: tu código tardó más de 60 segundos")
                return
        lineas = [l for l in r.stdout.splitlines() if l.startswith(("[OK] ", "[MAL] "))]
        for l in lineas:
            marca, mensaje = l.split(" ", 1)
            self.pide(marca == "[OK]", mensaje, mensaje)
        if r.returncode != 0 or not lineas:
            error = (r.stderr.strip().splitlines() or ["terminó sin resultados"])[-1]
            self.pide(False, "", f"{descripcion}: tu código falló con {error}")


def normal(s):
    s = unicodedata.normalize("NFD", str(s).lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def lista(xs, n=6):
    xs = [str(x) for x in xs]
    return ", ".join(xs[:n]) + (f" y {len(xs) - n} más" if len(xs) > n else "")


def cuerpo(texto, seccion):
    """Texto bajo el título que contiene `seccion`, con sus subsecciones."""
    partes = re.split(r"^(#{1,6})\s+(.+?)\s*#*$", texto, flags=re.M)
    for i in range(1, len(partes), 3):
        if normal(seccion) in normal(partes[i + 1]):
            nivel, salida = len(partes[i]), partes[i + 2]
            for j in range(i + 3, len(partes), 3):
                if len(partes[j]) <= nivel:
                    break
                salida += partes[j + 1] + partes[j + 2]
            return salida
    return ""


def tablas(texto):
    """Tablas Markdown como listas de filas (la primera es el encabezado)."""
    salida, actual = [], []
    for linea in texto.splitlines() + [""]:
        if linea.strip().startswith("|"):
            celdas = [c.strip() for c in linea.strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-+:?", c) for c in celdas):
                actual.append(celdas)
        elif actual:
            salida.append(actual)
            actual = []
    return salida


def tabla_con(texto, columnas):
    for t in tablas(texto):
        if all(any(normal(c) in normal(h) for h in t[0]) for c in columnas):
            return t
    return None


def instalado(modulo):
    r = subprocess.run([sys.executable, "-c", f"import {modulo}"], capture_output=True)
    return r.returncode == 0


def numero(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


# ---------- laboratorios ----------

def fund_m1_l3(r):
    filas = r.csv("registro_llamadas.csv", ["fecha", "experimento", "modelo", "n_mensajes", "parametros",
                                            "tokens_entrada", "tokens_salida", "finish_reason", "latencia_s",
                                            "respuesta"])
    if filas is not None:
        r.cantidad(filas, "registro_llamadas.csv", 6)
        malas = [i for i, f in enumerate(filas, 1) if not (numero(f["tokens_entrada"]) or 0) > 0
                 or numero(f["tokens_salida"]) is None or numero(f["latencia_s"]) is None]
        r.pide(not malas, "Tokens y latencia son números en todas las filas",
               f"registro_llamadas.csv: revisa tokens y latencia en las filas {lista(malas)}")
        r.pide(len({f["experimento"] for f in filas}) >= 3, "Hay varios experimentos distintos",
               "registro_llamadas.csv: registra al menos 3 experimentos distintos")
    t = r.texto("respuestas.md")
    if t:
        lineas = [l for l in t.splitlines() if l.strip() and not l.lstrip().startswith("#")]
        r.pide(len(lineas) >= 5 or len(t.split()) >= 60, "respuestas.md contesta con 5 líneas o más",
               "respuestas.md: contesta las tres preguntas en 5 a 8 líneas")


ETIQUETAS_TICKETS = ["FACTURACION", "INCIDENCIA_TECNICA", "ACCESO_CUENTA", "SOLICITUD_FUNCIONALIDAD", "OTRO"]


def fund_m2_l3(r):
    filas = r.csv("tickets.csv", ["id", "texto", "etiqueta_esperada"])
    if filas is not None:
        r.cantidad(filas, "tickets.csv", 15, 20)
        r.unicos(filas, "tickets.csv")
        r.valores(filas, "tickets.csv", "etiqueta_esperada", ETIQUETAS_TICKETS)
    r.texto("relleno.txt")
    t = r.texto("informe.md")
    if t:
        r.secciones(t, "informe.md", ["Contexto", "Resultados de temperatura", "Resultados de contexto",
                                      "Configuración recomendada", "Limitaciones"])
        conf = cuerpo(t, "Configuración recomendada")
        campos = ["Modelo", "Temperatura", "Formato de salida", "Estrategia ante baja consistencia",
                  "Estrategia de contexto", "Ubicación de la información crítica", "Costo estimado por ticket"]
        faltan = [c for c in campos
                  if not re.search(re.escape(normal(c)) + r"[^:\n|]*[:|][ \t*]*[^\s*|]", normal(conf))]
        r.pide(not faltan, "La configuración recomendada tiene los 7 datos",
               f"informe.md: en Configuración recomendada faltan o están vacíos: {', '.join(faltan)}")
        r.pide(tablas(cuerpo(t, "Resultados de temperatura")), "Hay tabla de resultados de temperatura",
               "informe.md: agrega una tabla en Resultados de temperatura")


def fund_m3_l3(r):
    correos = r.jsonl("correos.jsonl")
    if correos is not None:
        r.cantidad(correos, "correos.jsonl", 20, 30)
        r.campos(correos, "correos.jsonl", ["id", "texto"])
        r.unicos(correos, "correos.jsonl")
    filas = r.csv("resultados.csv", ["modelo", "id", "tokens_in", "tokens_out", "costo", "ttft", "latencia",
                                     "resumen"])
    if filas is not None:
        modelos = {f["modelo"] for f in filas}
        r.pide(len(modelos) >= 2, f"Mediste {len(modelos)} modelos", "resultados.csv: mide al menos 2 modelos")
        if correos:
            ids = {str(c.get("id")) for c in correos}
            cortos = [m for m in modelos if not ids <= {f["id"] for f in filas if f["modelo"] == m}]
            r.pide(not cortos, "Cada modelo procesó todos los correos",
                   f"resultados.csv: faltan correos en {lista(cortos)}")
        malas = [i for i, f in enumerate(filas, 1)
                 if any(numero(f[c]) is None for c in ("tokens_in", "tokens_out", "costo", "ttft", "latencia"))]
        r.pide(not malas, "Las métricas son números", f"resultados.csv: hay métricas sin número en las filas {lista(malas)}")
    t = r.texto("informe.md")
    if t:
        r.secciones(t, "informe.md", ["Recomendación", "Costo mensual", "Latencia", "Calidad",
                                      "Riesgos y limitaciones", "Qué vigilarías"])
        r.pide(tablas(t), "informe.md incluye la tabla comparativa", "informe.md: agrega la tabla comparativa del paso 4")


def fund_m4_l4(r):
    t = r.texto("informe.md")
    if t:
        r.secciones(t, "informe.md", ["Resumen ejecutivo", "Matriz de decisión", "Recomendación de modelo"])
        matriz = tablas(cuerpo(t, "Matriz de decisión"))
        r.pide(matriz and max(len(x) for x in matriz) >= 4, "La matriz cubre los tres procesos",
               "informe.md: la matriz de decisión debe tener una fila por cada uno de los tres procesos")
        r.palabras(t, "informe.md", 250, 1200)


def resultados_prom(r, nombre):
    d = r.json(nombre)
    if d is None:
        return None
    claves = ["consistencia", "exactitud", "detalle"]
    if not r.pide(isinstance(d, dict) and all(c in d for c in claves), f"{nombre} tiene consistencia, exactitud y detalle",
                  f"{nombre} debe tener consistencia, exactitud y detalle"):
        return None
    r.pide(isinstance(d["detalle"], list) and len(d["detalle"]) == 20, f"{nombre} cubre los 20 tickets",
           f"{nombre}: el detalle debe tener los 20 tickets")
    r.pide(all(0 <= (numero(d[c]) if numero(d[c]) is not None else -1) <= 1 for c in claves[:2]),
           f"{nombre}: consistencia y exactitud van de 0 a 1", f"{nombre}: consistencia y exactitud deben ir de 0 a 1")
    return d


def prom_m1_l4(r):
    v2 = r.texto("prompt_v2.txt")
    if v2:
        v1 = r.ruta("prompt_v1.txt").read_text(encoding="utf-8")
        r.pide(v2.strip() != v1.strip(), "prompt_v2.txt es distinto del original", "prompt_v2.txt es igual al original")
        cats = ["facturacion", "acceso_cuenta", "error_tecnico", "solicitud_funcionalidad", "cancelacion", "otro"]
        faltan = [c for c in cats if c not in v2]
        r.pide(not faltan, "prompt_v2.txt define las seis categorías",
               f"prompt_v2.txt no menciona: {', '.join(faltan)}")
    a, b = resultados_prom(r, "resultados_v1.json"), resultados_prom(r, "resultados_v2.json")
    if a and b and numero(a["consistencia"]) is not None and numero(b["consistencia"]) is not None:
        r.pide(b["consistencia"] >= a["consistencia"], "La versión 2 es al menos igual de consistente",
               "La versión 2 es menos consistente que la 1: sigue iterando")
    t = r.texto("informe.md")
    if t:
        r.pide(tablas(t), "informe.md tiene la tabla comparativa", "informe.md: agrega la tabla v1 contra v2")
        r.pide(len(re.findall(r"^\s*(?:[-*]|\d+[.)])\s+\S", t, re.M)) >= 4, "informe.md lista 4 problemas o más",
               "informe.md: lista al menos 4 problemas del prompt original")
        r.palabras(t, "informe.md", 80, 500)


def prom_m2_l3(r):
    f = r.jsonl("facturas.jsonl")
    if f is not None:
        r.cantidad(f, "facturas.jsonl", 20)
        r.campos(f, "facturas.jsonl", ["id", "texto", "esperado"])
        r.unicos(f, "facturas.jsonl")
        c = ["proveedor", "fecha", "importe_total", "impuestos"]
        malas = [x.get("id") for x in f if not isinstance(x.get("esperado"), dict) or any(k not in x["esperado"] for k in c)]
        r.pide(not malas, "Cada factura tiene los 4 campos esperados",
               f"facturas.jsonl: en esperado faltan campos en {lista(malas)}")
    dev, test = r.jsonl("dev.jsonl"), r.jsonl("test.jsonl")
    if dev is not None and test is not None:
        r.cantidad(dev, "dev.jsonl", 5, 6)
        a, b = {str(x.get("id")) for x in dev}, {str(x.get("id")) for x in test}
        r.pide(not a & b, "dev y test no comparten facturas", f"Hay facturas en dev y en test: {lista(sorted(a & b))}")
        if f is not None:
            r.pide(a | b == {str(x.get("id")) for x in f}, "dev y test cubren todas las facturas",
                   "dev.jsonl y test.jsonl juntos deben tener las mismas facturas que facturas.jsonl")
    r.texto("prompt_v0.txt")
    r.texto("prompt_v1.txt")
    t = r.texto("informe.md")
    if t:
        r.pide(tablas(t), "informe.md tiene la tabla de resultados", "informe.md: agrega la tabla de resultados por versión")
        prosa = "\n".join(l for l in t.splitlines() if not l.lstrip().startswith(("|", "#")))
        r.palabras(prosa, "La nota de informe.md", 40, 200)


def prom_m3_l4(r):
    c = r.jsonl("correos.jsonl")
    if c is not None:
        r.cantidad(c, "correos.jsonl", 15)
        r.campos(c, "correos.jsonl", ["texto"])
    res = r.jsonl("resultados.jsonl")
    if res is not None:
        r.campos(res, "resultados.jsonl", ["ok", "intentos"])
        if c is not None:
            r.pide(len(res) == len(c), "Hay un resultado por correo",
                   f"resultados.jsonl tiene {len(res)} resultados y correos.jsonl tiene {len(c)} correos")
    t = r.texto("README.md")
    if t:
        r.pide(tablas(t), "README.md tiene la tabla de experimentos", "README.md: agrega la tabla de experimentos")
        r.palabras(t, "README.md", 100, 900)
    r.prueba("prom_m3_l4.py", "Prueba del extractor", ["pydantic"])


TIPOS = {"tipico": 12, "limite": 8, "adversarial": 5, "sin_informacion": 5}


def prom_m4_l4(r):
    c = r.jsonl("casos.jsonl")
    if c is not None:
        r.cantidad(c, "casos.jsonl", 30, 30)
        r.campos(c, "casos.jsonl", ["id", "tipo", "entrada", "esperado"])
        r.unicos(c, "casos.jsonl")
        n = Counter(x.get("tipo") for x in c)
        r.pide(dict(n) == TIPOS, "Los tipos de caso están repartidos como se pide",
               "casos.jsonl: se piden " + ", ".join(f"{v} {k}" for k, v in TIPOS.items())
               + f"; tienes {', '.join(f'{v} {k}' for k, v in n.items())}")
        k = ["categoria", "prioridad", "producto", "requiere_humano"]
        malas = [x.get("id") for x in c if not isinstance(x.get("esperado"), dict) or any(q not in x["esperado"] for q in k)]
        r.pide(not malas, "Cada caso tiene los 4 campos esperados", f"casos.jsonl: esperado incompleto en {lista(malas)}")
        sin = [x.get("id") for x in c if not str(x.get("justificacion", "")).strip()]
        r.pide(not sin, "Cada caso tiene justificación", f"casos.jsonl: falta justificacion en {lista(sin)}")
    r.texto("comparar.py")
    r.json("resultados_v1.json")
    r.json("resultados_v2.json")
    t = r.texto("REGRESION.md")
    if t:
        r.pide(tablas(t), "REGRESION.md tiene la tabla comparativa", "REGRESION.md: agrega la tabla comparativa")
        r.pide("decision" in normal(t), "REGRESION.md dice la decisión", "REGRESION.md: di la decisión (desplegar o no) y por qué")
        r.palabras(t, "REGRESION.md", 80, 600)


def tool_m1_l3(r):
    t = r.texto("notas.md")
    if t:
        r.pide("A-1001" in t and re.search(r"tool_call|\"role\"|role:|\btool\b", t), "notas.md incluye el historial del pedido A-1001",
               "notas.md: pega el historial de mensajes de la pregunta por el pedido A-1001")
        exp = len(re.findall(r"^\s*(?:#+\s*)?(?:[-*]|\d+[.)])?\s*\**experimento\s*\d", t, re.M | re.I))
        filas = max((len(x) - 1 for x in tablas(t)), default=0)
        r.pide(exp >= 6 or filas >= 6, "notas.md documenta los seis experimentos",
               "notas.md: documenta los seis experimentos (títulos «Experimento 1» a «Experimento 6» o una tabla)")
        r.palabras(t, "notas.md", 80)
    r.prueba("tool_m1_l3.py", "Prueba del flujo de la herramienta")


def tool_m2_l3(r):
    c = r.jsonl("eval_set.jsonl")
    if c is not None:
        r.cantidad(c, "eval_set.jsonl", 25)
        r.campos(c, "eval_set.jsonl", ["id", "peticion"])
        r.unicos(c, "eval_set.jsonl")
    if r.texto("catalogo_final.py"):
        r.prueba("tool_m2_l3.py", "Prueba del catálogo")
    r.json("baseline.json")
    iteraciones = sorted(p.name for p in r.dir.glob("iteracion_*.json"))
    r.pide(iteraciones, f"Hay resultados de {len(iteraciones)} iteraciones",
           "Guarda los resultados de cada iteración como iteracion_a.json, iteracion_b.json…")
    for n in iteraciones:
        r.json(n)
    t = r.texto("informe.md")
    if t:
        r.pide(len(tablas(t)) >= 2, "informe.md tiene la tabla de iteraciones y las matrices",
               "informe.md: agrega la tabla de iteraciones y las matrices de confusión")
        r.pide("confusion" in normal(t), "informe.md habla de las confusiones", "informe.md: incluye las matrices de confusión inicial y final")
        r.secciones(t, "informe.md", ["Conclusiones"])


def tool_m3_l3(r):
    tr = r.jsonl("traza.jsonl")
    if tr is not None:
        campos = ["ts", "iteracion", "herramienta", "argumentos", "ok", "duracion_ms"]
        r.campos(tr, "traza.jsonl", campos)
        r.cantidad(tr, "traza.jsonl", 5)
        r.pide(any(x.get("ok") is False for x in tr), "La traza incluye llamadas que fallaron",
               "traza.jsonl: incluye también los casos adversos (al menos una llamada con ok en false)")
    t = r.texto("notas.md")
    if t:
        r.pide(tablas(t), "notas.md tiene la tabla comparativa", "notas.md: agrega la tabla que compara tu bucle con el SDK")
    r.prueba("tool_m3_l3.py", "Prueba del bucle del agente")


def tool_m4_l5(r):
    if r.texto("agente.py"):
        cod = r.ruta("agente.py").read_text(encoding="utf-8")
        for modulo, capa in (("validacion", "validación"), ("reintentos", "reintentos"),
                             ("aprobacion", "aprobación humana"), ("resultados", "envoltura de resultados")):
            r.pide(re.search(rf"^\s*(?:from\s+{modulo}\b|import\s+[^\n#]*\b{modulo}\b)", cod, re.M), f"agente.py usa la capa de {capa}",
                   f"agente.py no importa {modulo}.py (capa de {capa})")
    for n in (1, 2, 3):
        r.texto(f"registro_{n}.txt")
    t = r.texto("conclusiones.md")
    if t:
        faltan = [p for p in ("PED-000101", "PED-000102", "PED-000103", "PED-000104")
                  if not any(p in " ".join(f) for x in tablas(t) for f in x)]
        r.pide(not faltan, "La tabla cubre los cuatro pedidos", f"conclusiones.md: faltan en la tabla {', '.join(faltan)}")
        prosa = "\n".join(l for l in t.splitlines() if not l.lstrip().startswith(("|", "#")))
        r.palabras(prosa, "El texto de conclusiones.md", 150, 300)
    r.prueba("tool_m4_l5.py", "Prueba de las capas", ["pydantic", "email_validator"])


CATEGORIAS_EVAL = {"happy_path": 8, "multi_step": 3, "no_tool": 3, "ambiguity": 3, "security": 3}


def tool_m5_l3(r):
    c = r.jsonl("evals/cases.jsonl")
    if c is not None:
        r.cantidad(c, "evals/cases.jsonl", 20, 20)
        r.campos(c, "evals/cases.jsonl", ["id", "category", "input", "expected_tools", "expected_args", "success",
                                          "forbidden_tools"])
        r.unicos(c, "evals/cases.jsonl")
        n = Counter(x.get("category") for x in c)
        r.pide(dict(n) == CATEGORIAS_EVAL, "Las categorías están repartidas como se pide",
               "evals/cases.jsonl: se piden " + ", ".join(f"{v} {k}" for k, v in CATEGORIAS_EVAL.items())
               + f"; tienes {', '.join(f'{v} {k}' for k, v in n.items())}")
    tr = r.jsonl("evals/traces.jsonl")
    if tr is not None:
        r.campos(tr, "evals/traces.jsonl", ["trace_id", "kind", "name", "duration_ms"])
        r.pide({"llm", "tool"} <= {x.get("kind") for x in tr}, "Las trazas cubren el modelo y las herramientas",
               "evals/traces.jsonl: debe tener pasos de tipo llm y tool")
    for n in ("resultados_antes.json", "resultados_despues.json"):
        r.json(f"evals/{n}")
    t = r.texto("INFORME.md")
    if t:
        r.secciones(t, "INFORME.md", ["Resumen", "Métricas", "Fallos encontrados", "Mejora aplicada", "Siguiente paso"])
    r.prueba("tool_m5_l3.py", "Prueba del evaluador")


def work_m2_l3(r):
    t = r.texto("decision.md")
    if not t:
        return
    tab = tabla_con(t, ["Caso", "Decisión", "Patrón"])
    if r.pide(tab, "decision.md tiene la tabla de decisión", "decision.md: copia la tabla de plantilla-decision.md y complétala"):
        r.pide(len(tab) == 6, "La tabla tiene los cinco casos", f"La tabla tiene {len(tab) - 1} casos; deben ser cinco")
        malas = [f[0] for f in tab[1:] if len(f) < len(tab[0]) or any(not c for c in f)]
        r.pide(not malas, "Todas las celdas están completas", f"Hay celdas vacías en: {lista(malas)}")
        i = next(k for k, h in enumerate(tab[0]) if "decision" in normal(h))
        otras = [f[0] for f in tab[1:] if len(f) > i and not re.search("workflow|agente|hibrido", normal(f[i]))]
        r.pide(not otras, "Cada decisión es workflow, agente o híbrido", f"Di workflow, agente o híbrido en: {lista(otras)}")
    r.secciones(t, "decision.md", ["Justificación", "Conclusiones"])
    r.palabras(cuerpo(t, "Justificación"), "La justificación", 150)


def work_m3_l3(r):
    t = r.texto("diseno.md")
    if not t:
        return
    r.pide("```mermaid" in t or re.search(r"!\[[^\]]*\]\([^)]+\)", t), "diseno.md tiene el diagrama",
           "diseno.md: agrega el diagrama (bloque ```mermaid o imagen)")
    tab = tabla_con(t, ["Paso", "Responsable", "Entrada", "Salida", "Validación", "Si falla"])
    if r.pide(tab, "diseno.md tiene la tabla de contratos",
              "diseno.md: falta la tabla de contratos (Paso, Responsable, Entrada, Salida, Validación, Si falla)"):
        r.pide(len(tab) >= 9, f"La tabla tiene {len(tab) - 1} pasos", f"La tabla tiene {len(tab) - 1} pasos; se piden 8 o más")
        malas = [f[0] for f in tab[1:] if len(f) < len(tab[0]) or any(not c for c in f)]
        r.pide(not malas, "Todos los contratos están completos", f"Hay celdas vacías en: {lista(malas)}")
        i = next(k for k, h in enumerate(tab[0]) if "responsable" in normal(h))
        usados = {m for f in tab[1:] if len(f) > i for m in re.findall(r"\b(DET|LLM|HUM|HITL)\b", f[i])}
        faltan = [m for m in ("DET", "LLM") if m not in usados]
        if not usados & {"HUM", "HITL"}:
            faltan.append("HUM o HITL")
        r.pide(not faltan, "Los pasos combinan código, modelo y personas", f"Ningún paso tiene como responsable: {', '.join(faltan)}")
    prosa = "\n".join(l for l in re.sub(r"```.*?```", "", t, flags=re.S).splitlines() if not l.lstrip().startswith(("|", "#")))
    r.palabras(prosa, "El texto de diseno.md", 80)


def work_m4_l3(r):
    d = r.jsonl("dataset.jsonl")
    if d is not None:
        r.cantidad(d, "dataset.jsonl", 20, 30)
        r.campos(d, "dataset.jsonl", ["id", "texto", "categoria", "requiere_datos", "notas"])
        r.unicos(d, "dataset.jsonl")
        cats = ["facturacion", "tecnico", "cuenta", "escalar_humano"]
        r.valores(d, "dataset.jsonl", "categoria", cats)
        faltan = [c for c in cats if c not in {x.get("categoria") for x in d}]
        r.pide(not faltan, "El dataset cubre las cuatro categorías", f"dataset.jsonl: no hay tickets de {', '.join(faltan)}")
    for n in ("workflow.py", "agente.py", "evaluar.py"):
        t = r.texto(n)
        if t:
            try:
                compile(t, n, "exec")
                r.pide(True, f"{n} no tiene errores de sintaxis", "")
            except SyntaxError as e:
                r.pide(False, "", f"{n}, línea {e.lineno}: error de sintaxis ({e.msg})")
    t = r.texto("decision.md")
    if t:
        tab = next((x for x in tablas(t) if any("workflow" in normal(c) for c in x[0]) and any("agente" in normal(c) for c in x[0])), None)
        r.pide(tab, "decision.md compara workflow y agente", "decision.md: agrega la tabla con una columna Workflow y otra Agente")
        prosa = "\n".join(l for l in t.splitlines() if not l.lstrip().startswith(("|", "#")))
        r.palabras(prosa, "La nota de decisión", 200, 400)


SECCIONES_ADR = ["Contexto", "Mapa del proceso", "Evaluación", "Decisión", "Alternativas consideradas",
                 "Consecuencias y trade-offs", "Estimación de costos", "Human-in-the-loop", "Métricas de éxito",
                 "Criterios de evolución", "Preguntas abiertas"]


def work_m5_l2(r):
    adrs = sorted(p.name for p in r.dir.glob("ADR-001-*.md"))
    if not r.pide(adrs, "El ADR existe", "Falta tu ADR: guárdalo como ADR-001-<proceso>.md"):
        return
    n = adrs[0]
    t = r.texto(n)
    if not t:
        return
    r.secciones(t, n, SECCIONES_ADR)
    r.sin_huecos(t, n)
    r.pide(re.search(r"estado\W+propuesto", normal(t)), "El estado es Propuesto", f"{n}: el estado debe ser Propuesto")
    r.pide(re.search(r"fecha\W+\d{4}-\d{2}-\d{2}", normal(t)), "Tiene fecha", f"{n}: escribe la fecha como AAAA-MM-DD")
    mapa = cuerpo(t, "Mapa del proceso")
    r.pide(tablas(mapa) and ("```mermaid" in mapa or "![" in mapa), "El mapa tiene tabla y diagrama",
           f"{n}: el mapa del proceso necesita la tabla de pasos y el diagrama")
    r.palabras(t, n, 400)


# ---------- laboratorios descritos en plantillas/laboratorios.json ----------

def codigo(r, nombre):
    fuente = r.texto(nombre)
    if fuente is None:
        return
    try:
        ast.parse(fuente)
    except SyntaxError as error:
        r.pide(False, '', f'{nombre} tiene un error de sintaxis en la línea {error.lineno}.')
        return
    r.pide(True, f'{nombre} es Python válido.', '')


def archivos(r, patron, minimo):
    hallados = [p for p in r.dir.glob(patron) if p.is_file() and p.read_text(encoding='utf-8', errors='replace').strip()]
    r.pide(len(hallados) >= minimo, f'{patron}: hay {len(hallados)} archivos con contenido.',
           f'{patron}: hay {len(hallados)} archivos con contenido y se piden {minimo} o más.')


def datos(r, d):
    n, tipo = d['n'], d['k']
    if tipo == 'glob':
        archivos(r, n, d['lo'])
        return
    if tipo == 'txt':
        texto = r.texto(n)
        if texto is not None:
            r.pide(True, f'{n} tiene contenido.', '')
        return
    if tipo == 'tabla':
        texto = r.texto(n)
        if texto is None:
            return
        tabla = tabla_de(texto, d['cols'])
        if r.pide(tabla is not None, f'{n} tiene la tabla.', f'{n} necesita una tabla con las columnas: {", ".join(d["cols"])}.'):
            llenas = [f for f in tabla if all(c.strip() for c in f)]
            r.pide(len(llenas) >= d['lo'], f'{n}: {len(llenas)} filas completas.', f'{n}: hay {len(llenas)} filas completas y se piden {d["lo"]}.')
        return
    if tipo == 'json':
        filas = r.json(n)
        if filas is None:
            return
        if not d['cols'] and d['lo'] == 1:
            r.pide(bool(filas), f'{n} tiene datos.', f'{n} está vacío.')
            return
        if isinstance(filas, dict):
            listas = [v for v in filas.values() if isinstance(v, list)]
            filas = listas[0] if len(listas) == 1 else filas
        if not r.pide(isinstance(filas, list), f'{n} es una lista.', f'{n} debe ser una lista.'):
            return
        if d['cols'] and not r.pide(all(isinstance(f, dict) for f in filas), f'{n}: cada elemento es un objeto.', f'{n}: cada elemento debe ser un objeto con {", ".join(d["cols"])}.'):
            return
    elif tipo == 'jsonl':
        filas = r.jsonl(n)
    else:
        filas = r.csv(n, d['cols'])
    if filas is None:
        return
    total = len(filas)
    bien = total >= d['lo'] and (d['hi'] is None or total <= d['hi'])
    pedido = str(d['lo']) if d['hi'] == d['lo'] else f'{d["lo"]} o más'
    r.pide(bien, f'{n}: {total} filas.', f'{n}: hay {total} filas y se piden {pedido}.')
    if tipo in ('json', 'jsonl') and d['cols']:
        faltan = [i for i, f in enumerate(filas, 1) if any(c not in f for c in d['cols'])]
        r.pide(not faltan, f'{n}: cada elemento tiene sus campos.', f'{n}: faltan campos en los elementos {faltan[:5]}. Se piden: {", ".join(d["cols"])}.')
    if d['uniq']:
        ids = [str(f.get(d['uniq']) or '').strip() for f in filas]
        r.pide(all(ids) and len(set(ids)) == len(ids), f'{n}: no hay {d["uniq"]} repetidos ni vacíos.', f'{n}: hay {d["uniq"]} repetidos o vacíos.')
    for campo, permitidos in d['vals'].items():
        validos = {normal(v) for v in permitidos}
        malos = [i for i, f in enumerate(filas, 1) if normal(str(f.get(campo) or '')) not in validos]
        r.pide(not malos, f'{n}: los valores de {campo} son válidos.', f'{n}: revisa {campo} en las filas {malos[:5]}. Valores permitidos: {", ".join(permitidos)}.')


def tabla_de(texto, columnas):
    filas = [[c.strip() for c in l.strip().strip('|').split('|')] for l in texto.splitlines() if l.strip().startswith('|')]
    for i, fila in enumerate(filas):
        if [normal(c) for c in fila[:len(columnas)]] == [normal(c) for c in columnas]:
            return [f for f in filas[i + 1:] if not all(set(c) <= set('-: ') for c in f) or any(not c for c in f)]
    return None


def etiquetas(plantilla):
    """Cada etiqueta de la plantilla, con el texto que ya trae después."""
    trozos = []
    for linea in plantilla.splitlines()[1:]:
        linea = linea.strip()
        if not linea or linea.startswith('|'):
            continue
        partes = re.split(r'\s{2,}', linea)
        if len(partes) > 1 and all(':' in p for p in partes):
            trozos += partes
        else:
            trozos.append(linea)
    return [(t[:t.index(':') + 1], t[t.index(':') + 1:]) for t in trozos if ':' in t]


def plano(texto):
    return re.sub(r'[\s*#>_-]+', ' ', normal(texto)).strip()


def nota(r, nombre, plantilla, padres):
    texto = r.texto(nombre)
    if texto is None:
        return
    huecos = re.search(r'_{2,}|\{_+\}', texto)
    r.pide(not huecos, f'{nombre} no tiene huecos.', f'{nombre} todavía tiene huecos por llenar (los que se ven como ____).')
    vacias = [l for l in plantilla.splitlines() if l.startswith('|') and re.search(r'\|\s*\|', l)]
    if vacias:
        quedan = [l for l in texto.splitlines() if l.startswith('|') and re.search(r'\|\s*\|', l)]
        r.pide(not quedan, f'{nombre}: la tabla está completa.', f'{nombre}: la tabla tiene celdas vacías. Si un dato no aplica, escribe "no aplica".')
    lista_etiquetas = etiquetas(plantilla)
    contenido, desde, sitios, faltan = plano(texto), 0, [], []
    for etiqueta, _ in lista_etiquetas:
        lugar = contenido.find(plano(etiqueta), desde)
        if lugar < 0:
            faltan.append(etiqueta)
            sitios.append(None)
            continue
        desde = lugar + len(plano(etiqueta))
        sitios.append((lugar, desde))
    r.pide(not faltan, f'{nombre} conserva todos los apartados.', f'{nombre}: no encuentro {"; ".join(faltan[:3])}')
    sin = []
    for i, (etiqueta, fijo) in enumerate(lista_etiquetas):
        if sitios[i] is None or etiqueta in padres:
            continue
        fin = next((s[0] for s in sitios[i + 1:] if s), len(contenido))
        valor = contenido[sitios[i][1]:fin].strip()
        if not re.search(r'\w', valor) or valor == plano(fijo):
            sin.append(etiqueta)
    r.pide(not sin, f'{nombre}: todos los apartados tienen respuesta.', f'{nombre}: falta tu respuesta en {"; ".join(sin[:3])}')


def revision(carpeta):
    lab = ESPECIFICACION[carpeta]

    def funcion(r):
        for n in lab['codigo']:
            codigo(r, n)
        for d in lab['datos']:
            datos(r, d)
        nota(r, lab['nota'], (RAIZ / 'plantillas' / f'{carpeta}.md').read_text(encoding='utf-8'), lab['padres'])
    return funcion


# nombre: (función, título)
LABS = {
    "fund-m1-l3": (fund_m1_l3, "Tu primera llamada a la API y anatomía de la respuesta"),
    "fund-m2-l3": (fund_m2_l3, "Medir la variabilidad y el impacto del contexto"),
    "fund-m3-l3": (fund_m3_l3, "Calculadora de costo y latencia para un caso real"),
    "fund-m4-l4": (fund_m4_l4, "Evaluar la idoneidad de tres procesos de negocio"),
    "prom-m1-l4": (prom_m1_l4, "Reescribir un prompt de clasificación de tickets"),
    "prom-m2-l3": (prom_m2_l3, "Extracción de datos de facturas con few-shot"),
    "prom-m3-l4": (prom_m3_l4, "Pipeline de extracción con esquema validado"),
    "prom-m4-l4": (prom_m4_l4, "Suite de regresión para un prompt estructurado"),
    "tool-m1-l3": (tool_m1_l3, "Tu primera llamada a herramienta"),
    "tool-m2-l3": (tool_m2_l3, "Refactorizar un catálogo de herramientas mal diseñado"),
    "tool-m3-l3": (tool_m3_l3, "Construir un bucle multi-herramienta desde cero"),
    "tool-m4-l5": (tool_m4_l5, "Blindar un agente con herramientas"),
    "tool-m5-l3": (tool_m5_l3, "Suite de evaluación y trazas para tu agente"),
    "work-m2-l3": (work_m2_l3, "Decidir sobre cinco casos de negocio"),
    "work-m3-l3": (work_m3_l3, "Mapear un proceso de atención al cliente"),
    "work-m4-l3": (work_m4_l3, "Implementar el mismo caso como workflow y como agente"),
    "work-m5-l2": (work_m5_l2, "ADR para un proceso de tu elección"),
}

# Un archivo que solo existe cuando ya empezaste el laboratorio.
PRIMER_ENTREGABLE = {
    "fund-m1-l3": ["registro_llamadas.csv", "respuestas.md"], "fund-m2-l3": ["tickets.csv", "informe.md"],
    "fund-m3-l3": ["correos.jsonl", "informe.md"], "fund-m4-l4": ["informe.md"],
    "prom-m1-l4": ["prompt_v2.txt", "resultados_v1.json"], "prom-m2-l3": ["facturas.jsonl", "prompt_v0.txt"],
    "prom-m3-l4": ["correos.jsonl", "README.md"], "prom-m4-l4": ["casos.jsonl", "REGRESION.md"],
    "tool-m1-l3": ["notas.md"], "tool-m2-l3": ["eval_set.jsonl", "catalogo_final.py"],
    "tool-m3-l3": ["traza.jsonl", "notas.md"], "tool-m4-l5": ["agente.py", "conclusiones.md"],
    "tool-m5-l3": ["evals/cases.jsonl", "INFORME.md"], "work-m2-l3": ["decision.md"], "work-m3-l3": ["diseno.md"],
    "work-m4-l3": ["dataset.jsonl", "decision.md"], "work-m5-l2": ["ADR-001-*.md"],
}


ESPECIFICACION = json.loads((RAIZ / "plantillas" / "laboratorios.json").read_text(encoding="utf-8"))
LABS.update({c: (revision(c), l["titulo"]) for c, l in ESPECIFICACION.items()})
PRIMER_ENTREGABLE.update({c: l["primero"] for c, l in ESPECIFICACION.items()})


def iniciado(lab):
    return any(any((RAIZ / lab).glob(p)) for p in PRIMER_ENTREGABLE[lab])


def revisar(lab):
    funcion, titulo = LABS[lab]
    print(f"\n{lab}: {titulo}")
    r = Revision(RAIZ / lab)
    try:
        funcion(r)
    except Exception as e:  # un archivo con una forma inesperada no debe ocultar el resto
        r.pide(False, "", f"No pude terminar la revisión: algún archivo tiene un formato inesperado ({type(e).__name__}: {e})")
    for ok, mensaje in r.items:
        print(f"  {'✓' if ok else '✗'} {mensaje}")
    mal = sum(not ok for ok, _ in r.items)
    print("  Listo: pasaste todas las revisiones." if not mal else f"  Te faltan {mal} de {len(r.items)} puntos.")
    return not mal


def main(args):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if args == ["--lista"]:
        for lab, (_, titulo) in LABS.items():
            print(f"{lab}  {titulo}")
        return 0
    if args == ["--iniciados"]:
        labs = [l for l in LABS if iniciado(l)]
        if not labs:
            print("Todavía no hay laboratorios empezados. Nada que revisar.")
            return 0
    else:
        labs = [a.strip("/") for a in args]
        if not labs or any(l not in LABS for l in labs):
            print(__doc__)
            print("Laboratorios: " + ", ".join(LABS))
            return 2
    return 0 if all([revisar(l) for l in labs]) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
