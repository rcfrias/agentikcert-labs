# llm.py
import os
import time
from openai import OpenAI

client = OpenAI()
REGISTRO = []

def pedir(paso: str, instrucciones: str, entrada: str, esquema):
    inicio = time.perf_counter()
    r = client.responses.parse(
        model=os.environ["MODEL_NAME"],
        instructions=instrucciones,
        input=entrada,
        text_format=esquema,
    )
    REGISTRO.append({
        "paso": paso,
        "entrada": r.usage.input_tokens,
        "salida": r.usage.output_tokens,
        "segundos": round(time.perf_counter() - inicio, 2),
    })
    if r.output_parsed is None:
        raise ValueError(f"{paso}: el modelo no devolvió un objeto válido")
    return r.output_parsed
