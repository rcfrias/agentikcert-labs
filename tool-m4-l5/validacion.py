from pydantic import BaseModel, Field, EmailStr, ValidationError
from typing import Literal

class BuscarClienteArgs(BaseModel):
    model_config = {"extra": "forbid"}
    email: EmailStr

class ConsultarPedidoArgs(BaseModel):
    model_config = {"extra": "forbid"}
    pedido_id: str = Field(pattern=r"^PED-[0-9]{6}$")

class CrearTicketArgs(BaseModel):
    model_config = {"extra": "forbid"}
    cliente_id: str = Field(pattern=r"^CLI-[0-9]{6}$")
    prioridad: Literal["baja", "media", "alta"]
    resumen: str = Field(min_length=10, max_length=500)

VALIDADORES = {
    "buscar_cliente": BuscarClienteArgs,
    "consultar_pedido": ConsultarPedidoArgs,
    "crear_ticket": CrearTicketArgs,
}

def validar(nombre, args_crudos):
    if nombre not in VALIDADORES:
        return None, f"Herramienta desconocida: {nombre}"
    try:
        return VALIDADORES[nombre](**args_crudos), None
    except ValidationError as e:
        return None, f"Argumentos inválidos: {e.errors()}"
