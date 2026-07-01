from pydantic import BaseModel
from typing import Optional

# ==========================
# CLIENTES
# ==========================

# Datos que envía el usuario al crear un cliente
class ClienteCrear(BaseModel):
    nombre: str
    edad: int
    descripcion: Optional[str] = None


# Datos completos del cliente (incluye id)
class Cliente(ClienteCrear):
    id: Optional[int] = None


# ==========================
# FACTURAS
# ==========================

class Facturas(BaseModel):
    id: Optional[int] = None
    cliente_id: int
    fecha: Optional[str] = None
    valor_total: float


# ==========================
# TRANSACCIONES
# ==========================

class Transaccion(BaseModel):
    id: Optional[int] = None
    factura_id: int
    descripcion: str
    monto: float
    fecha_pago: Optional[str] = None