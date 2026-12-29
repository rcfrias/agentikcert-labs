import json
from schema import ExtraccionCorreo

SCHEMA_JSON = json.dumps(ExtraccionCorreo.model_json_schema(), ensure_ascii=False, indent=2)

SYSTEM_PROMPT = f'''Eres un clasificador de correos de soporte de una empresa de software.
Tu tarea es extraer datos del correo del cliente.

Reglas:
- Responde ÚNICAMENTE con un objeto JSON válido, sin texto adicional ni bloques de código.
- Si un dato no aparece en el correo, usa null. No inventes valores.
- numero_pedido sólo si aparece con formato PED-123456.
- resumen: una frase en español, máximo 200 caracteres.
- requiere_respuesta_humana = true si el cliente está enojado, amenaza con darse de baja o menciona acciones legales.

Esquema JSON que debe cumplir tu respuesta:
{SCHEMA_JSON}
'''

# extractor.py
import json
from pydantic import ValidationError
from schema import ExtraccionCorreo
from llm import call_model

MAX_REINTENTOS = 2

def extraer(correo: str, system_prompt: str) -> dict:
    messages = [
        {'role': 'system', 'content': system_prompt},
        {'role': 'user', 'content': correo},
    ]
    intentos = 0
    ultimo_error = None
    while intentos <= MAX_REINTENTOS:
        intentos += 1
        raw = call_model(messages)
        try:
            data = json.loads(raw)
            obj = ExtraccionCorreo.model_validate(data)
            return {'ok': True, 'data': obj.model_dump(), 'intentos': intentos}
        except json.JSONDecodeError as e:
            ultimo_error = f'La respuesta no es JSON válido: {e}'
        except ValidationError as e:
            ultimo_error = f'El JSON no cumple el esquema:\n{e}'
        messages.append({'role': 'assistant', 'content': raw})
        messages.append({'role': 'user', 'content': (
            f'{ultimo_error}\nCorrige la respuesta. Devuelve sólo el JSON corregido.'
        )})
    return {'ok': False, 'error': ultimo_error, 'intentos': intentos}
