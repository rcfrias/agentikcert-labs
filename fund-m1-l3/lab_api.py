from openai import OpenAI

client = OpenAI()
MODELO = 'nombre-del-modelo'

respuesta = client.chat.completions.create(
    model=MODELO,
    messages=[
        {'role': 'user', 'content': 'Resume en una frase qué es una factura proforma.'}
    ],
)

print(respuesta)

mensajes = [
    {'role': 'system', 'content': 'Eres un asistente administrativo. Respondes siempre en una sola línea, sin adornos, en español neutro.'},
    {'role': 'user', 'content': 'Resume en una frase qué es una factura proforma.'}
]

mensajes = [
    {'role': 'system', 'content': 'Eres un asistente administrativo. Respondes en una sola línea.'},
    {'role': 'user', 'content': 'Resume en una frase qué es una factura proforma.'},
    {'role': 'assistant', 'content': 'Es un documento previo a la factura definitiva que detalla la oferta sin valor fiscal.'},
    {'role': 'user', 'content': '¿Y en qué se diferencia de un presupuesto?'}
]

respuesta = client.chat.completions.create(
    model=MODELO,
    messages=[{'role': 'user', 'content': 'Explica en detalle los pasos para dar de alta a un proveedor nuevo en una empresa.'}],
    max_tokens=30,
)
print(respuesta.choices[0].finish_reason)
print(respuesta.choices[0].message.content)

import time

inicio = time.perf_counter()
respuesta = client.chat.completions.create(model=MODELO, messages=mensajes)
latencia = time.perf_counter() - inicio
print(f'Latencia: {latencia:.2f} s')

import csv, time, os
from datetime import datetime

ARCHIVO = 'registro_llamadas.csv'

def llamar_y_registrar(experimento, mensajes, **params):
    inicio = time.perf_counter()
    r = client.chat.completions.create(model=MODELO, messages=mensajes, **params)
    latencia = time.perf_counter() - inicio
    fila = {
        'fecha': datetime.now().isoformat(timespec='seconds'),
        'experimento': experimento,
        'modelo': r.model,
        'n_mensajes': len(mensajes),
        'parametros': str(params),
        'tokens_entrada': r.usage.prompt_tokens,
        'tokens_salida': r.usage.completion_tokens,
        'finish_reason': r.choices[0].finish_reason,
        'latencia_s': round(latencia, 2),
        'respuesta': r.choices[0].message.content[:200],
    }
    nuevo = not os.path.exists(ARCHIVO)
    with open(ARCHIVO, 'a', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=fila.keys())
        if nuevo:
            w.writeheader()
        w.writerow(fila)
    return r
