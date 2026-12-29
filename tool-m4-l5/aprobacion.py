HERRAMIENTAS_SENSIBLES = {"crear_ticket"}

def pedir_aprobacion(nombre, args):
    print("\n=== APROBACIÓN REQUERIDA ===")
    print(f"Herramienta: {nombre}")
    for k, v in args.model_dump().items():
        print(f"  {k}: {v}")
    respuesta = input("¿Aprobar? [s/N]: ").strip().lower()
    return respuesta == "s"

def ejecutar_con_control(nombre, args):
    if nombre in HERRAMIENTAS_SENSIBLES and not pedir_aprobacion(nombre, args):
        return {"estado": "rechazado", "motivo": "El operador humano no aprobó la acción."}
    return ejecutar(nombre, args)
