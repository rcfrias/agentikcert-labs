import json
import os

if os.path.exists("traza.jsonl"):
    os.remove("traza.jsonl")  # es una copia: tu traza real no se toca

import anthropic
import agente
from comun import pide


def correr(guion, **kw):
    anthropic.GUION[:] = guion
    anthropic.PETICIONES.clear()
    return agente.ejecutar_agente("Tarea de prueba", **kw)


def resultados(peticion):
    ultimo = peticion["messages"][-1]
    c = ultimo["content"]
    return [b for b in c if isinstance(b, dict) and b.get("type") == "tool_result"] if isinstance(c, list) else []


u, t = anthropic.usar, anthropic.texto
fin = correr([[u("a", "buscar_cliente", {"consulta": "Ana"}), u("b", "buscar_cliente", {"consulta": "Luis"})], [t("Listo")]])
pide(fin == "Listo", "El bucle termina cuando el modelo deja de pedir herramientas",
     "ejecutar_agente debe devolver el texto final del modelo")
res = resultados(anthropic.PETICIONES[1]) if len(anthropic.PETICIONES) > 1 else []
pide([r["tool_use_id"] for r in res] == ["a", "b"], "Dos llamadas en un turno devuelven dos resultados juntos",
     "Cuando el modelo pide dos herramientas en un turno, devuelve los dos tool_result en un solo mensaje")

correr([[u("x", "herramienta_que_no_existe", {})], [t("fin")]])
res = resultados(anthropic.PETICIONES[1]) if len(anthropic.PETICIONES) > 1 else []
pide(res and res[0].get("is_error"), "Una herramienta desconocida regresa como error al modelo",
     "Una herramienta desconocida debe regresar un tool_result con is_error")

correr([[u("y", "consultar_facturas", {"argumento_raro": 1})], [t("fin")]])
res = resultados(anthropic.PETICIONES[1]) if len(anthropic.PETICIONES) > 1 else []
pide(res and res[0].get("is_error"), "Un argumento inválido no tumba el bucle",
     "Si la herramienta falla, regresa el error al modelo con is_error")

correr([[u("z", "buscar_cliente", {"consulta": "Ana"})]], max_iter=3)
pide(len(anthropic.PETICIONES) == 3, "El bucle respeta max_iter", "El bucle debe detenerse al llegar a max_iter")

filas = [json.loads(l) for l in open("traza.jsonl", encoding="utf-8")] if os.path.exists("traza.jsonl") else []
pide(len(filas) >= 7 and not all(f.get("ok") for f in filas), "Cada llamada queda en la traza, también las fallidas",
     "Registra en traza.jsonl todas las llamadas, con ok en false cuando fallan")
