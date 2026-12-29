"""Modelo simulado: devuelve, en orden, las respuestas que la prueba deja en GUION."""
import copy
from types import SimpleNamespace

GUION = []
PETICIONES = []


def texto(t):
    return SimpleNamespace(type="text", text=t)


def usar(id_, nombre, args):
    return SimpleNamespace(type="tool_use", id=id_, name=nombre, input=args)


def _crear(**kw):
    PETICIONES.append({**kw, "messages": copy.deepcopy(kw["messages"])})
    bloques = GUION[min(len(PETICIONES), len(GUION)) - 1]
    motivo = "tool_use" if any(b.type == "tool_use" for b in bloques) else "end_turn"
    return SimpleNamespace(content=bloques, stop_reason=motivo, role="assistant",
                           usage=SimpleNamespace(input_tokens=10, output_tokens=5))


class Anthropic:
    def __init__(self, **_):
        self.messages = SimpleNamespace(create=_crear)
