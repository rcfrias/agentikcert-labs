CATALOGO_INICIAL = [
    {"name": "get_data", "description": "Obtiene datos.",
     "parameters": {"type": "object", "properties": {"query": {"type": "string"}}}},
    {"name": "search", "description": "Busca cosas en el sistema.",
     "parameters": {"type": "object", "properties": {"q": {"type": "string"}}}},
    {"name": "info", "description": "Info del cliente.",
     "parameters": {"type": "object", "properties": {"x": {"type": "string"}}}},
    {"name": "update", "description": "Actualiza un registro.",
     "parameters": {"type": "object", "properties": {"id": {"type": "string"}, "data": {"type": "object"}}}},
    {"name": "send", "description": "Envía.",
     "parameters": {"type": "object", "properties": {"to": {"type": "string"}, "msg": {"type": "string"}}}}
]
