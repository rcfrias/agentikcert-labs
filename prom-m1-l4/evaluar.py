import json
from collections import Counter

N_EJECUCIONES = 5

def call_llm(system: str, user: str) -> str:
    """Implementa aquí la llamada a tu proveedor."""
    raise NotImplementedError

def normalizar(salida: str) -> str:
    return salida.strip().lower()

def evaluar(system: str, plantilla_user: str, tickets: list[dict]) -> dict:
    consistentes, aciertos, total = 0, 0, 0
    detalle = []
    for t in tickets:
        salidas = [
            normalizar(call_llm(system, plantilla_user.format(ticket=t["ticket"])))
            for _ in range(N_EJECUCIONES)
        ]
        conteo = Counter(salidas)
        if len(conteo) == 1:
            consistentes += 1
        aciertos += sum(1 for s in salidas if s == t["esperada"])
        total += len(salidas)
        detalle.append({"id": t["id"], "salidas": dict(conteo)})
    return {
        "consistencia": consistentes / len(tickets),
        "exactitud": aciertos / total,
        "detalle": detalle,
    }

tickets = json.load(open("tickets.json", encoding="utf-8"))
base = evaluar("", "Clasifica este ticket de soporte en una categoría.\n\nTicket: {ticket}", tickets)
print(json.dumps(base, ensure_ascii=False, indent=2))
