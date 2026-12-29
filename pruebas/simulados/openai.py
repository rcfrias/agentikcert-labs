"""Modelo simulado: pide la herramienta en la primera llamada y contesta en la segunda."""
import copy
import json
from types import SimpleNamespace

PETICIONES = []


class Mensaje:
    def __init__(self, contenido=None, llamadas=None):
        self.role, self.content, self.tool_calls = "assistant", contenido, llamadas

    def model_dump(self, exclude_none=False, **_):
        d = {"role": self.role, "content": self.content}
        if self.tool_calls:
            d["tool_calls"] = [{"id": t.id, "type": "function", "function": {
                "name": t.function.name, "arguments": t.function.arguments}} for t in self.tool_calls]
        return {k: v for k, v in d.items() if v is not None} if exclude_none else d

    def model_dump_json(self, indent=None, **_):
        return json.dumps(self.model_dump(), indent=indent, ensure_ascii=False)

    def __deepcopy__(self, _):
        return self


def _crear(**kw):
    PETICIONES.append(copy.deepcopy(kw))
    if len(PETICIONES) == 1:
        llamada = SimpleNamespace(id="call_prueba_7", type="function", function=SimpleNamespace(
            name="consultar_estado_pedido", arguments='{"id_pedido": "A-1001"}'))
        eleccion = SimpleNamespace(finish_reason="tool_calls", message=Mensaje(llamadas=[llamada]))
    else:
        eleccion = SimpleNamespace(finish_reason="stop", message=Mensaje("Tu pedido llega pronto."))
    return SimpleNamespace(choices=[eleccion], usage=SimpleNamespace(prompt_tokens=10, completion_tokens=5, total_tokens=15))


class OpenAI:
    def __init__(self, **_):
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=_crear))
