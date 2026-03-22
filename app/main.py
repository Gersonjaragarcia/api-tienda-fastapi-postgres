from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas, database

# Crea las tablas en Postgres
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Mi API con Postgres")

# --- ENDPOINT PARA CREAR USUARIO ---

@app.post("/usuarios/", response_model=schemas.UsuarioOut)
def crear_usuario(usuario: schemas.UsuarioCreate, db: Session = Depends(database.get_db)):
    # 1. Verificar si el email ya existe para evitar duplicados
    db_usuario = db.query(models.Usuario).filter(models.Usuario.email == usuario.email).first()
    if db_usuario:
        raise HTTPException(status_code=400, detail="El email ya está registrado")
    
    # 2. Crear la instancia del modelo con los datos recibidos
    nuevo_usuario = models.Usuario(
        nombre=usuario.nombre,
        email=usuario.email,
        password=usuario.password # En el futuro aprenderemos a encriptarla
    )
    
    # 3. Guardar en PostgreSQL
    db.add(nuevo_usuario)
    db.commit()
    db.refresh(nuevo_usuario) # Recarga el objeto para obtener el ID generado
    
    return nuevo_usuario

# --- ENDPOINT PARA LISTAR USUARIOS ---

@app.get("/usuarios/", response_model=list[schemas.UsuarioOut])
def obtener_usuarios(db: Session = Depends(database.get_db)):
    usuarios = db.query(models.Usuario).all()
    return usuarios

# --- ENDPOINTS PARA PRODUCTOS ---

@app.post("/productos/", response_model=schemas.ProductoOut)
def crear_producto(producto: schemas.ProductoCreate, db: Session = Depends(database.get_db)):
    # 1. Verificar si el SKU ya existe (para no repetir productos)
    db_producto = db.query(models.Producto).filter(models.Producto.sku == producto.sku).first()
    if db_producto:
        raise HTTPException(status_code=400, detail="Este SKU ya está registrado")
    
    # 2. Crear instancia del modelo
    nuevo_producto = models.Producto(**producto.dict())
    
    # 3. Guardar en Postgres
    db.add(nuevo_producto)
    db.commit()
    db.refresh(nuevo_producto)
    
    return nuevo_producto

@app.get("/productos/", response_model=list[schemas.ProductoOut])
def listar_productos(db: Session = Depends(database.get_db)):
    return db.query(models.Producto).all()


# --- ENDPOINTS PARA PEDIDOS ---

@app.post("/pedidos/", response_model=schemas.PedidoOut)
def crear_pedido(pedido: schemas.PedidoCreate, db: Session = Depends(database.get_db)):
    # 1. Verificar que el usuario existe antes de crear el pedido
    usuario_existe = db.query(models.Usuario).filter(models.Usuario.id == pedido.usuario_id).first()
    if not usuario_existe:
        raise HTTPException(status_code=404, detail="El usuario no existe")
    
    # 2. Crear instancia del pedido
    nuevo_pedido = models.Pedido(**pedido.dict())
    
    # 3. Guardar en Postgres
    db.add(nuevo_pedido)
    db.commit()
    db.refresh(nuevo_pedido)
    
    return nuevo_pedido

@app.get("/pedidos/", response_model=list[schemas.PedidoOut])
def listar_pedidos(db: Session = Depends(database.get_db)):
    return db.query(models.Pedido).all()

@app.get("/usuarios/{usuario_id}/pedidos", response_model=list[schemas.PedidoOut])
def obtener_pedidos_usuario(usuario_id: int, db: Session = Depends(database.get_db)):
    # Buscamos todos los pedidos donde el usuario_id coincida
    pedidos = db.query(models.Pedido).filter(models.Pedido.usuario_id == usuario_id).all()
    if not pedidos:
        raise HTTPException(status_code=404, detail="Este usuario no tiene pedidos registrados")
    return pedidos

