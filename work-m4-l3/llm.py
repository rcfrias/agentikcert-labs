# llm.py
import time

REGISTRO = []  # cada llamada: tokens_in, tokens_out, segundos, etiqueta

def llamar_llm(mensajes, herramientas=None, etiqueta=""):
    inicio = time.perf_counter()
    respuesta = cliente_del_proveedor(mensajes, herramientas)  # adapta a tu SDK
    REGISTRO.append({
        "etiqueta": etiqueta,
        "tokens_in": respuesta.uso.entrada,
        "tokens_out": respuesta.uso.salida,
        "segundos": time.perf_counter() - inicio,
    })
    return respuesta
