import json
import sys
import types

RESPUESTAS, VISTOS = [], []


def call_model(messages, *a, **k):
    VISTOS.append([dict(m) for m in messages])
    return RESPUESTAS[min(len(VISTOS), len(RESPUESTAS)) - 1]


llm = types.ModuleType("llm")
llm.call_model = call_model
sys.modules["llm"] = llm

from comun import pide
from extractor import extraer

BUENA = json.dumps({"categoria": "incidencia", "prioridad": "alta", "nombre_cliente": None, "numero_pedido": "PED-123456",
                    "producto": None, "resumen": "No puede entrar a su cuenta.", "requiere_respuesta_humana": False})


def correr(*respuestas):
    RESPUESTAS[:] = respuestas
    VISTOS.clear()
    return extraer("Hola, no puedo entrar.", "sistema")


r = correr(BUENA)
pide(r.get("ok") and r.get("intentos") == 1, "Una respuesta válida pasa al primer intento", "Una respuesta válida debe pasar al primer intento")
r = correr("esto no es JSON", BUENA)
pide(r.get("ok") and r.get("intentos") == 2, "Si la respuesta no es JSON, reintenta y se recupera", "Si la respuesta no es JSON, el extractor debe reintentar")
pide(len(VISTOS) > 1 and len(VISTOS[1]) > len(VISTOS[0]), "El reintento le explica el error al modelo", "En el reintento, agrega el error a los mensajes")
r = correr(BUENA.replace("incidencia", "inventada"), BUENA)
pide(r.get("ok") and r.get("intentos") == 2, "Una categoría fuera del esquema se rechaza", "El esquema debe rechazar categorías que no existen")
r = correr("nunca JSON")
pide(r.get("ok") is False and r.get("error") and len(VISTOS) <= 5, "Si nunca se corrige, termina con un error claro", "Si el modelo nunca se corrige, regresa ok=False con el error")
