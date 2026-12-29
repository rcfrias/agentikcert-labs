# workflow.py
CATEGORIAS = ["facturacion", "tecnico", "cuenta", "escalar_humano"]

PROMPTS = {
    "facturacion": "Eres agente de facturación. Responde con empatía...",
    "tecnico": "Eres soporte técnico. Da pasos concretos...",
    "cuenta": "Gestionas accesos y datos de cuenta...",
}

def clasificar(texto):
    r = llamar_llm([
        {"role": "system", "content": f"Clasifica el ticket en una de: {CATEGORIAS}. Responde solo la categoría."},
        {"role": "user", "content": texto},
    ], etiqueta="clasificar")
    cat = r.texto.strip()
    return cat if cat in CATEGORIAS else "escalar_humano"  # fallo seguro

def resolver(ticket):
    cat = clasificar(ticket["texto"])
    if cat == "escalar_humano":
        return {"categoria": cat, "respuesta": None, "pasos": ["clasificar"]}
    r = llamar_llm([
        {"role": "system", "content": PROMPTS[cat]},
        {"role": "user", "content": ticket["texto"]},
    ], etiqueta="responder")
    return {"categoria": cat, "respuesta": r.texto, "pasos": ["clasificar", "responder"]}
