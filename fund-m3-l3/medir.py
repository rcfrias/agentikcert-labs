import json, time, statistics, csv
from openai import OpenAI

# Rellena con los datos reales de tus dos modelos
MODELOS = {
    "modelo_a": {"nombre": "NOMBRE_MODELO_A", "base_url": None,
                 "precio_in": 0.0, "precio_out": 0.0},  # USD por 1M tokens
    "modelo_b": {"nombre": "NOMBRE_MODELO_B", "base_url": None,
                 "precio_in": 0.0, "precio_out": 0.0},
}

SYSTEM = ("Resume el correo en un máximo de 3 viñetas: petición del cliente, "
          "urgencia (baja/media/alta) y siguiente acción. No inventes datos.")

def llamar(cfg, texto, temperature=0.0, max_tokens=150):
    client = OpenAI(base_url=cfg["base_url"]) if cfg["base_url"] else OpenAI()
    t0 = time.perf_counter()
    ttft = None
    salida = []
    usage = None
    stream = client.chat.completions.create(
        model=cfg["nombre"],
        messages=[{"role": "system", "content": SYSTEM},
                  {"role": "user", "content": texto}],
        temperature=temperature, max_tokens=max_tokens,
        stream=True, stream_options={"include_usage": True},
    )
    for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content:
            if ttft is None:
                ttft = time.perf_counter() - t0
            salida.append(chunk.choices[0].delta.content)
        if getattr(chunk, "usage", None):
            usage = chunk.usage
    total = time.perf_counter() - t0
    tin, tout = usage.prompt_tokens, usage.completion_tokens
    costo = tin / 1e6 * cfg["precio_in"] + tout / 1e6 * cfg["precio_out"]
    return {"tokens_in": tin, "tokens_out": tout, "costo": costo,
            "ttft": ttft, "latencia": total, "resumen": "".join(salida)}

def percentil(valores, p):
    v = sorted(valores)
    k = max(0, int(round(p / 100 * len(v))) - 1)
    return v[k]

if __name__ == "__main__":
    correos = [json.loads(l) for l in open("correos.jsonl", encoding="utf-8")]
    filas = []
    for clave, cfg in MODELOS.items():
        for c in correos:
            r = llamar(cfg, c["texto"])
            filas.append({"modelo": clave, "id": c["id"], **r})
    with open("resultados.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=filas[0].keys())
        w.writeheader(); w.writerows(filas)
    for clave in MODELOS:
        fs = [f for f in filas if f["modelo"] == clave]
        lat = [f["latencia"] for f in fs]
        print(clave,
              "costo medio:", statistics.mean(f["costo"] for f in fs),
              "in medio:", statistics.mean(f["tokens_in"] for f in fs),
              "out medio:", statistics.mean(f["tokens_out"] for f in fs),
              "TTFT p50:", percentil([f["ttft"] for f in fs], 50),
              "lat p50:", percentil(lat, 50), "lat p95:", percentil(lat, 95))
