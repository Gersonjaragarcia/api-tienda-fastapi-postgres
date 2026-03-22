from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

# --- SCHEMAS DE USUARIO ---

class UsuarioBase(BaseModel):
    nombre: str
    email: EmailStr # Valida que sea un correo real (ej: usuario@gmail.com)

class UsuarioCreate(UsuarioBase):
    password: str # Se usa solo al registrarse

class UsuarioOut(UsuarioBase):
    id: int
    creado_en: datetime

    class Config:
        from_attributes = True # Permite que Pydantic lea modelos de SQLAlchemy

# --- SCHEMAS DE PRODUCTO ---

class ProductoBase(BaseModel):
    nombre: str
    descripcion: Optional[str] = None
    precio: float
    stock: int = 0
    categoria: str
    sku: str

class ProductoCreate(ProductoBase):
    pass # Usamos los mismos campos de la base

class ProductoOut(ProductoBase):
    id: int
    creado_en: datetime

    class Config:
        from_attributes = True

# --- SCHEMAS DE PEDIDO ---

class PedidoBase(BaseModel):
    usuario_id: int
    total: float
    direccion_envio: str
    metodo_pago: Optional[str] = "tarjeta"

class PedidoCreate(PedidoBase):
    pass

class PedidoOut(PedidoBase):
    id: int
    estado: str
    fecha_pedido: datetime

    class Config:
        from_attributes = True
