# agente.py
MAX_PASOS = 6  # límite duro: sin él, el costo no tiene techo

def resolver(ticket):
    mensajes = [
        {"role": "system", "content": "Resuelve el ticket. Usa herramientas si necesitas datos. Termina llamando a 'responder' o 'escalar_a_humano'."},
        {"role": "user", "content": ticket["texto"]},
    ]
    traza = []
    for paso in range(MAX_PASOS):
        r = llamar_llm(mensajes, herramientas=HERRAMIENTAS, etiqueta=f"agente_paso_{paso}")
        if not r.llamada_herramienta:
            traza.append("sin_herramienta")
            break
        nombre, args = r.llamada_herramienta.nombre, r.llamada_herramienta.args
        traza.append(nombre)
        if nombre == "responder":
            return {"categoria": args["categoria"], "respuesta": args["texto"], "pasos": traza}
        if nombre == "escalar_a_humano":
            return {"categoria": "escalar_humano", "respuesta": None, "pasos": traza}
        resultado = EJECUTAR[nombre](**args)
        mensajes += [r.como_mensaje(), mensaje_resultado(r, resultado)]
    return {"categoria": "escalar_humano", "respuesta": None, "pasos": traza + ["limite_alcanzado"]}
