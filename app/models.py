from sqlalchemy import Column, Integer, String, Float, DateTime, Text, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class Usuario(Base):
    __tablename__ = "usuarios" 
    
    id = Column(Integer, primary_key=True, index=True) # Corregido Column
    nombre = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)
    creado_en = Column(DateTime, default=datetime.utcnow) 
    
    # Relación: Un usuario puede tener muchos pedidos
    pedidos = relationship("Pedido", back_populates="usuario")

class Producto(Base): # Cambiado a singular (estándar de clases)
    __tablename__ = "productos" 
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    descripcion = Column(Text, nullable=True)
    precio = Column(Float, nullable=False) # Corregido 'presion' a 'precio'
    stock = Column(Integer, default=0)     # Corregido 'defaul' a 'default'
    categoria = Column(String, index=True) # Corregido 'categorias' a 'categoria'
    sku = Column(String, unique=True, index=True)
    creado_en = Column(DateTime, default=datetime.utcnow)

class Pedido(Base):
    __tablename__ = "pedidos"

    id = Column(Integer, primary_key=True, index=True)
    # IMPORTANTE: Debe coincidir con el __tablename__ de Usuario ("usuarios")
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    
    total = Column(Float, nullable=False)
    estado = Column(String, default="pendiente") 
    direccion_envio = Column(Text, nullable=False)
    metodo_pago = Column(String, nullable=True)
    fecha_pedido = Column(DateTime, default=datetime.utcnow)

    # Relación inversa
    usuario = relationship("Usuario", back_populates="pedidos")

    
