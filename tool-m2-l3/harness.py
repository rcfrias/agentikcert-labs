import json
from jsonschema import validate, ValidationError

def llamar_modelo(peticion, herramientas):
    """Devuelve (nombre_herramienta | None, argumentos | None).
    Implementa con tu proveedor; usa temperatura 0."""
    raise NotImplementedError

def evaluar(catalogo, casos, mapa_intencion, repeticiones=3):
    esquemas = {h["name"]: h["parameters"] for h in catalogo}
    resultados = []
    for caso in casos:
        esperada = mapa_intencion[caso["id"]]
        for _ in range(repeticiones):
            nombre, args = llamar_modelo(caso["peticion"], catalogo)
            seleccion_ok = (nombre == esperada)
            args_ok = None
            if nombre and nombre in esquemas:
                try:
                    validate(args, esquemas[nombre]); args_ok = True
                except ValidationError:
                    args_ok = False
            resultados.append({"id": caso["id"], "elegida": nombre,
                               "esperada": esperada, "seleccion_ok": seleccion_ok,
                               "args_ok": args_ok})
    return resultados
