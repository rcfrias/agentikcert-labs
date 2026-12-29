import json, time
from jsonschema import validate, ValidationError
from pipeline import ejecutar_pipeline, ESQUEMA  # tu código del módulo anterior

def cargar_casos(ruta):
    with open(ruta, encoding="utf-8") as f:
        return [json.loads(linea) for linea in f if linea.strip()]

def evaluar_caso(caso, version_prompt):
    inicio = time.time()
    resultado = ejecutar_pipeline(caso["entrada"], version_prompt=version_prompt)
    latencia = time.time() - inicio

    salida = resultado.get("salida")
    valido = False
    if salida is not None:
        try:
            validate(instance=salida, schema=ESQUEMA)
            valido = True
        except ValidationError:
            pass

    campos = {}
    for campo, esperado in caso["esperado"].items():
        aceptables = caso.get("aceptables", {}).get(campo, [esperado])
        obtenido = salida.get(campo) if valido else None
        campos[campo] = obtenido in aceptables

    return {
        "id": caso["id"],
        "tipo": caso["tipo"],
        "valido": valido,
        "intentos": resultado.get("intentos", 1),
        "campos": campos,
        "exacto": valido and all(campos.values()),
        "latencia": round(latencia, 2),
        "salida": salida,
    }

if __name__ == "__main__":
    import sys
    version = sys.argv[1]
    casos = cargar_casos("casos.jsonl")
    resultados = [evaluar_caso(c, version) for c in casos]
    with open(f"resultados_{version}.json", "w", encoding="utf-8") as f:
        json.dump(resultados, f, ensure_ascii=False, indent=2)
