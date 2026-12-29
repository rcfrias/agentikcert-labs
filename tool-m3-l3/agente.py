# agente.py
import os, json, time
import anthropic
from herramientas import REGISTRO
from definiciones import TOOLS

client = anthropic.Anthropic()
MODELO = os.environ["MODELO"]  # el modelo que uses en tu cuenta
SISTEMA = "Eres un agente de soporte. Verifica con datos antes de actuar."

def ejecutar_agente(tarea: str, max_iter: int = 8) -> str:
    mensajes = [{"role": "user", "content": tarea}]
    for i in range(max_iter):
        resp = client.messages.create(
            model=MODELO, max_tokens=1024, system=SISTEMA,
            tools=TOOLS, messages=mensajes,
        )
        mensajes.append({"role": "assistant", "content": resp.content})

        if resp.stop_reason != "tool_use":
            return "".join(b.text for b in resp.content if b.type == "text")

        llamadas = [b for b in resp.content if b.type == "tool_use"]
        resultados = ejecutar_llamadas(llamadas, iteracion=i)
        mensajes.append({"role": "user", "content": resultados})

    return "[Detenido: se alcanzó el límite de iteraciones]"

def ejecutar_una(llamada) -> dict:
    fn = REGISTRO.get(llamada.name)
    if fn is None:
        return {"type": "tool_result", "tool_use_id": llamada.id,
                "content": f"Herramienta desconocida: {llamada.name}", "is_error": True}
    try:
        salida = fn(**llamada.input)
        return {"type": "tool_result", "tool_use_id": llamada.id,
                "content": json.dumps(salida, ensure_ascii=False)}
    except Exception as e:
        return {"type": "tool_result", "tool_use_id": llamada.id,
                "content": f"Error: {type(e).__name__}: {e}", "is_error": True}

from concurrent.futures import ThreadPoolExecutor

def ejecutar_llamadas(llamadas, iteracion: int) -> list:
    with ThreadPoolExecutor(max_workers=4) as ex:
        resultados = list(ex.map(lambda ll: registrar(ll, iteracion), llamadas))
    return resultados

def registrar(llamada, iteracion: int) -> dict:
    inicio = time.perf_counter()
    resultado = ejecutar_una(llamada)
    with open("traza.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({
            "ts": time.time(),
            "iteracion": iteracion,
            "herramienta": llamada.name,
            "argumentos": llamada.input,
            "ok": not resultado.get("is_error", False),
            "duracion_ms": round((time.perf_counter() - inicio) * 1000, 1),
        }, ensure_ascii=False) + "\n")
    return resultado

if __name__ == "__main__":
    print(ejecutar_agente("Ana Pérez dice que en marzo de 2024 le cobramos dos veces la suscripción. Compruébalo y, si es cierto, abre un ticket de prioridad alta para facturación."))
