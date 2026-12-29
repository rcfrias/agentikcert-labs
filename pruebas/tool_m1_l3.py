import contextlib
import io
import json
import runpy

import openai
from comun import pide

with contextlib.redirect_stdout(io.StringIO()):
    runpy.run_path("lab_tool_call.py", run_name="__main__")

p = openai.PETICIONES
if pide(len(p) >= 2, "El script llama al modelo, ejecuta la función y vuelve a llamar",
        "El script debe llamar al modelo otra vez después de ejecutar la función"):
    pide(p[0].get("tools"), "La primera llamada ofrece la herramienta", "La primera llamada no incluye tools")
    msgs = [m if isinstance(m, dict) else m.model_dump(exclude_none=True) for m in p[1]["messages"]]
    pide(any(m["role"] == "assistant" and m.get("tool_calls") for m in msgs),
         "El historial conserva la petición de herramienta", "Falta agregar el mensaje del asistente al historial")
    tool = [m for m in msgs if m["role"] == "tool"]
    pide(tool and tool[0].get("tool_call_id") == "call_prueba_7", "El resultado lleva el tool_call_id correcto",
         "El mensaje de la herramienta debe llevar el mismo tool_call_id que la petición")
    try:
        dato = json.loads(tool[0]["content"])
    except Exception:
        dato = {}
    pide(isinstance(dato, dict) and dato.get("estado"), "El modelo recibe el estado del pedido como JSON",
         "El contenido del resultado debe ser el JSON con el estado del pedido")
