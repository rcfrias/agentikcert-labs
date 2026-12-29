import json
from mi_llm import llamar_modelo  # tu wrapper

CAMPOS = ["proveedor", "fecha", "importe_total", "impuestos"]

def normalizar(campo, valor):
    if valor is None:
        return None
    if campo in ("importe_total", "impuestos"):
        return round(float(valor), 2)
    if campo == "proveedor":
        v = str(valor).lower().replace(",", "").replace(".", "")
        return " ".join(v.split())
    return str(valor).strip()

def cargar(ruta):
    with open(ruta, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]

def evaluar(prompt_sistema, casos):
    aciertos = {c: 0 for c in CAMPOS}
    errores = []
    for caso in casos:
        salida = llamar_modelo(prompt_sistema, caso["texto"])
        try:
            pred = json.loads(salida)
        except json.JSONDecodeError:
            pred = {}
            errores.append((caso["id"], "JSON_INVALIDO", salida[:80]))
        for c in CAMPOS:
            try:
                ok = normalizar(c, pred.get(c)) == normalizar(c, caso["esperado"][c])
            except (ValueError, TypeError):
                ok = False
            if ok:
                aciertos[c] += 1
            else:
                errores.append((caso["id"], c, pred.get(c), caso["esperado"][c]))
    n = len(casos)
    return {c: round(aciertos[c] / n, 2) for c in CAMPOS}, errores
