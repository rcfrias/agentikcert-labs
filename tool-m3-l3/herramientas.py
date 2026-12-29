# herramientas.py
import uuid

CLIENTES = [
    {"id": "C-101", "nombre": "Ana Pérez", "email": "ana@ejemplo.com"},
    {"id": "C-102", "nombre": "Luis Gómez", "email": "luis@ejemplo.com"},
]

FACTURAS = {
    "C-101": [
        {"id": "F-001", "fecha": "2024-03-02", "concepto": "Suscripción Pro", "importe": 49.0},
        {"id": "F-002", "fecha": "2024-03-02", "concepto": "Suscripción Pro", "importe": 49.0},
        {"id": "F-003", "fecha": "2024-04-02", "concepto": "Suscripción Pro", "importe": 49.0},
    ]
}

TICKETS = []

def buscar_cliente(consulta: str) -> dict:
    q = consulta.lower()
    encontrados = [c for c in CLIENTES if q in c["nombre"].lower() or q in c["email"]]
    return {"resultados": encontrados}

def consultar_facturas(cliente_id: str, mes: str) -> dict:
    facturas = [f for f in FACTURAS.get(cliente_id, []) if f["fecha"].startswith(mes)]
    return {"cliente_id": cliente_id, "mes": mes, "facturas": facturas}

def crear_ticket(cliente_id: str, asunto: str, descripcion: str, prioridad: str) -> dict:
    ticket = {"id": f"T-{uuid.uuid4().hex[:6]}", "cliente_id": cliente_id,
              "asunto": asunto, "descripcion": descripcion, "prioridad": prioridad}
    TICKETS.append(ticket)
    return {"ticket": ticket}

REGISTRO = {
    "buscar_cliente": buscar_cliente,
    "consultar_facturas": consultar_facturas,
    "crear_ticket": crear_ticket,
}
