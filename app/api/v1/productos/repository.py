from app.core import db
from app.models.producto import Producto
from app.models.categoria import Categoria
from .schemas import ProductoCreate, ProductoUpdate

#Helpers

def _find_categoria(id_categoria:int):
    return next((c for c in db.categoria if c.id == id_categoria), None)

def _to_dict(producto: Producto) -> dict:
    categoria = _find_categoria(producto.categoria_id)
    return {
        "id": producto.id,
        "nombre": producto.nombre,
        "precio": producto.precio,
        "stock": producto.stock,
        "activo": producto.activo,
        "categoria": {
            "id": categoria.id,
            "nombre": categoria.nombre
        } if categoria else None
    }

def list_productos() -> list[dict]:
    return [_to_dict(c) for c in db.productos]

def get_by_id(producto_id:int)->dict:
    p = next((p for p in db.productos if p.id == producto_id), None)
    return _to_dict(p) if p else None

def search_by_nombre(query:str)->list[dict]:
    return [_to_dict(p) for p in db.productos if query.lower() in p.nombre.lower()]

def ensure_categoria(categoria_id: int) -> tuple[bool, str]:
    if _find_categoria(categoria_id) is None:
        return False,f"La categoria {categoria_id} no existe"
    return True, ""

def create(data:ProductoCreate)->dict:
    nuevo = Producto(
        id = db.bump_producto_id(),
        nombre = data.nombre,
        precio = data.precio,
        stock = data.stock,
        categoria_id = data.categoria_id
    )
    db.productos.append(nuevo)
    return _to_dict(nuevo)

def update(producto_id:int,data:ProductoUpdate)->dict:
    p = next((p for p in db.productos if p.id == producto_id),None)
    if p is None:
        return None
    cambios = data.model_dump(exclude_unset=True)   # solo lo enviado
    for k, v in cambios.items():
        setattr(p, k, v)
    return _to_dict(p)


def delete(producto_id:int)->bool:
    p = next((p for p in db.productos if p.id == producto_id),None)
    if p is None:
        return False
    db.productos.remove(p)
    return True
