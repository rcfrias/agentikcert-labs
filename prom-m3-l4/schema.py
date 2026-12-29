# schema.py
from typing import Literal, Optional
from pydantic import BaseModel, Field, field_validator
import re

class ExtraccionCorreo(BaseModel):
    categoria: Literal['incidencia', 'facturacion', 'peticion_funcionalidad', 'otro']
    prioridad: Literal['baja', 'media', 'alta', 'critica']
    nombre_cliente: Optional[str] = None
    numero_pedido: Optional[str] = None
    producto: Optional[str] = None
    resumen: str = Field(max_length=200)
    requiere_respuesta_humana: bool

    @field_validator('numero_pedido')
    @classmethod
    def formato_pedido(cls, v):
        if v is not None and not re.fullmatch(r'PED-\d{6}', v):
            raise ValueError('numero_pedido debe tener formato PED-123456 o ser null')
        return v
