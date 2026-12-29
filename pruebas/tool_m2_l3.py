import re

import catalogo_final as c
from comun import pide

listas = [v for k, v in vars(c).items() if not k.startswith("_") and isinstance(v, list) and v
          and all(isinstance(h, dict) and "name" in h for h in v)]
if pide(listas, "catalogo_final.py define el catálogo", "catalogo_final.py debe definir una lista de herramientas con name"):
    cat = max(listas, key=len)
    nombres = [h["name"] for h in cat]
    pide(len(set(nombres)) == len(nombres), "Los nombres no se repiten", "Hay nombres de herramientas repetidos")
    raros = [n for n in nombres if not re.fullmatch(r"[a-zA-Z0-9_-]{1,64}", n)]
    pide(not raros, "Los nombres son válidos para las API", f"Nombres no válidos: {raros}")
    cortas = [h["name"] for h in cat if len(str(h.get("description", "")).split()) < 10]
    pide(not cortas, "Cada herramienta explica qué hace y cuándo usarla", f"Descripción muy corta en: {', '.join(cortas)}")
    esq = {h["name"]: h.get("parameters") or h.get("input_schema") or {} for h in cat}
    malos = [n for n, s in esq.items() if s.get("type") != "object" or any(r not in s.get("properties", {}) for r in s.get("required", []))]
    pide(not malos, "Los esquemas son coherentes", f"Esquema incorrecto en: {', '.join(malos)}")
    sin = [f"{n}.{k}" for n, s in esq.items() for k, v in s.get("properties", {}).items() if not (v.get("description") or v.get("enum"))]
    pide(not sin, "Cada parámetro tiene descripción", f"Parámetros sin descripción: {', '.join(sin[:6])}")
