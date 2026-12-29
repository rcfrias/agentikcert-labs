import json

PEDIDOS = {
    "A-1001": {"estado": "enviado", "transportista": "Estafeta", "entrega_estimada": "2025-03-14"},
    "A-1002": {"estado": "en preparación", "transportista": None, "entrega_estimada": None},
    "A-1003": {"estado": "entregado", "transportista": "SEUR", "entrega_estimada": "2025-03-02"},
}

def consultar_estado_pedido(id_pedido: str) -> dict:
    pedido = PEDIDOS.get(id_pedido)
    if pedido is None:
        return {"error": f"No existe ningún pedido con id {id_pedido}"}
    return {"id_pedido": id_pedido, **pedido}

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "consultar_estado_pedido",
            "description": (
                "Devuelve el estado actual de un pedido de la tienda: estado, "
                "transportista y fecha estimada de entrega. Úsala cuando el usuario "
                "pregunte dónde está su pedido o cuándo llegará."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "id_pedido": {
                        "type": "string",
                        "description": "Identificador del pedido, con formato A-NNNN (por ejemplo, A-1001)."
                    }
                },
                "required": ["id_pedido"],
                "additionalProperties": False
            }
        }
    }
]

import os
from openai import OpenAI

client = OpenAI()
MODEL = os.environ["MODEL_NAME"]

messages = [
    {"role": "system", "content": "Eres el asistente de atención al cliente de una tienda online."},
    {"role": "user", "content": "Hola, ¿cuándo me llega el pedido A-1001?"},
]

respuesta_1 = client.chat.completions.create(
    model=MODEL,
    messages=messages,
    tools=TOOLS,
)

mensaje_asistente = respuesta_1.choices[0].message
print("finish_reason:", respuesta_1.choices[0].finish_reason)
print(mensaje_asistente.model_dump_json(indent=2))

FUNCIONES = {"consultar_estado_pedido": consultar_estado_pedido}

messages.append(mensaje_asistente)  # imprescindible: el historial debe incluir la petición de herramienta

for tool_call in mensaje_asistente.tool_calls or []:
    nombre = tool_call.function.name
    try:
        args = json.loads(tool_call.function.arguments)
    except json.JSONDecodeError:
        resultado = {"error": "Argumentos no válidos (JSON mal formado)"}
    else:
        if nombre in FUNCIONES:
            resultado = FUNCIONES[nombre](**args)
        else:
            resultado = {"error": f"Herramienta desconocida: {nombre}"}

    print(f"Ejecutado {nombre}({args if 'args' in dir() else '?'}) ->", resultado)

    messages.append({
        "role": "tool",
        "tool_call_id": tool_call.id,
        "content": json.dumps(resultado, ensure_ascii=False),
    })

respuesta_2 = client.chat.completions.create(
    model=MODEL,
    messages=messages,
    tools=TOOLS,
)

print("finish_reason:", respuesta_2.choices[0].finish_reason)
print("Respuesta final:", respuesta_2.choices[0].message.content)

for i, m in enumerate(messages):
    d = m if isinstance(m, dict) else m.model_dump(exclude_none=True)
    print(f"--- [{i}] {d['role']} ---")
    print(json.dumps(d, ensure_ascii=False, indent=2))
