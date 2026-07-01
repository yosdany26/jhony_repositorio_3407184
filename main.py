from fastapi import FastAPI
from modelos.cliente import Cliente, ClienteCrear, Facturas, Transaccion
from datetime import datetime

app = FastAPI()

# ==========================
# BASES DE DATOS TEMPORALES
# ==========================

lista_clientes = []
lista_facturas = []
lista_transacciones = []

id_cliente_inc = 1
id_factura_inc = 1
id_transaccion_inc = 1


# ==========================
# INICIO
# ==========================

@app.get("/")
def inicio():
    return {"mensaje": "Sistema Integral ReCal Tech - FastAPI"}


# ==========================
# CLIENTES
# ==========================

@app.get("/clientes")
def listar_clientes():
    return {"clientes": lista_clientes}


@app.post("/clientes")
def crear_cliente(datos: ClienteCrear):
    global id_cliente_inc

    nuevo = datos.model_dump()
    nuevo["id"] = id_cliente_inc

    lista_clientes.append(nuevo)

    id_cliente_inc += 1

    return {
        "mensaje": "Cliente creado correctamente",
        "cliente": nuevo
    }


@app.put("/clientes/{id}")
def editar_cliente(id: int, datos: ClienteCrear):

    for i, cliente in enumerate(lista_clientes):

        if cliente["id"] == id:

            actualizado = datos.model_dump()
            actualizado["id"] = id

            lista_clientes[i] = actualizado

            return {
                "mensaje": "Cliente actualizado",
                "cliente": actualizado
            }

    return {"error": "Cliente no encontrado"}


@app.delete("/clientes/{id}")
def eliminar_cliente(id: int):

    for i, cliente in enumerate(lista_clientes):

        if cliente["id"] == id:

            eliminado = lista_clientes.pop(i)

            return {
                "mensaje": "Cliente eliminado",
                "cliente": eliminado
            }

    return {"error": "Cliente no encontrado"}


# ==========================
# FACTURAS
# ==========================

@app.get("/facturas")
def listar_facturas():
    return {"facturas": lista_facturas}


@app.post("/facturas")
def crear_factura(datos: Facturas):

    global id_factura_inc

    cliente = next(
        (c for c in lista_clientes if c["id"] == datos.cliente_id),
        None
    )

    if cliente is None:
        return {"error": "El cliente no existe"}

    nueva = datos.model_dump()

    nueva["id"] = id_factura_inc
    nueva["fecha"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    lista_facturas.append(nueva)

    id_factura_inc += 1

    return {
        "mensaje": "Factura creada",
        "factura": nueva
    }


@app.delete("/facturas/{id}")
def eliminar_factura(id: int):

    for i, factura in enumerate(lista_facturas):

        if factura["id"] == id:

            eliminada = lista_facturas.pop(i)

            return {
                "mensaje": "Factura eliminada",
                "factura": eliminada
            }

    return {"error": "Factura no encontrada"}


# ==========================
# TRANSACCIONES
# ==========================

@app.get("/transacciones")
def listar_transacciones():
    return {"transacciones": lista_transacciones}


@app.post("/transacciones")
def crear_transaccion(datos: Transaccion):

    global id_transaccion_inc

    factura = next(
        (f for f in lista_facturas if f["id"] == datos.factura_id),
        None
    )

    if factura is None:
        return {"error": "La factura no existe"}

    nueva = datos.model_dump()

    nueva["id"] = id_transaccion_inc
    nueva["fecha_pago"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    lista_transacciones.append(nueva)

    id_transaccion_inc += 1

    return {
        "mensaje": "Transacción registrada",
        "transaccion": nueva
    }


@app.delete("/transacciones/{id}")
def eliminar_transaccion(id: int):

    for i, transaccion in enumerate(lista_transacciones):

        if transaccion["id"] == id:

            eliminada = lista_transacciones.pop(i)

            return {
                "mensaje": "Transacción eliminada",
                "transaccion": eliminada
            }

    return {"error": "Transacción no encontrada"}