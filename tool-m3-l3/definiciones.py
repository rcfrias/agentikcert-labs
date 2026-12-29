TOOLS = [
    {
        "name": "buscar_cliente",
        "description": "Busca clientes por nombre o email. Úsala SIEMPRE antes de cualquier otra herramienta para obtener el cliente_id.",
        "input_schema": {
            "type": "object",
            "properties": {"consulta": {"type": "string", "description": "Nombre completo o email"}},
            "required": ["consulta"],
        },
    },
    {
        "name": "consultar_facturas",
        "description": "Devuelve las facturas de un cliente en un mes concreto.",
        "input_schema": {
            "type": "object",
            "properties": {
                "cliente_id": {"type": "string", "pattern": "^C-[0-9]+$"},
                "mes": {"type": "string", "pattern": "^[0-9]{4}-[0-9]{2}$", "description": "Formato AAAA-MM"},
            },
            "required": ["cliente_id", "mes"],
        },
    },
    {
        "name": "crear_ticket",
        "description": "Abre un ticket de soporte. Úsala sólo tras verificar el problema con datos.",
        "input_schema": {
            "type": "object",
            "properties": {
                "cliente_id": {"type": "string"},
                "asunto": {"type": "string", "maxLength": 120},
                "descripcion": {"type": "string"},
                "prioridad": {"type": "string", "enum": ["baja", "media", "alta"]},
            },
            "required": ["cliente_id", "asunto", "descripcion", "prioridad"],
        },
    },
]
