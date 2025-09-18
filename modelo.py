import sqlite3
from decorador import (
    alta_decorador,
    consulta_decorador,
    baja_decorador,
    actualizar_decorador,
)
from validarProducto import Validacion
from observador import *


class BaseDatos:
    def __init__(self, nombre_db):
        self.nombre_db = nombre_db

    def crear_base(self):
        self.con = sqlite3.connect(self.nombre_db)
        return self.con
        # función para crear tabla

    def crear_tabla(self):
        self.cursor = self.con.cursor()
        sql = """CREATE TABLE IF NOT EXISTS productos (
                id_producto INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                precio REAL,
                fecha_vencimiento TEXT NOT NULL,
                laboratorio TEXT NOT NULL,
                codigo_producto TEXT NOT NULL
                );"""
        self.cursor.execute(sql)
        self.con.commit()


base1 = BaseDatos("farmacia.db")
base1.crear_base()
base1.crear_tabla()


class Crud(BaseDatos):
    def __init__(self):
        self.observadores = []

    def agregar_observador(self, ob):
        self.observadores.append(ob)

    def quitar_observador(self, ob):
        self.observadores.remove(ob)

    def notificar_observadores(self, accion, dato):
        for observador in self.observadores:
            observador.update(accion, dato)

    def mostrar_stock(
        self,
    ):
        self.con = base1.crear_base()
        self.cursor = self.con.cursor()
        nuevos_items = self.cursor.execute("""SELECT * FROM productos""")
        resultado = nuevos_items.fetchall()
        return resultado

    # función para dar el alta de todos los items del producto
    @alta_decorador
    def alta(self, nombre, precio, fecha_vencimiento, laboratorio, codigo_producto):
        self.con = base1.crear_base()
        self.validar_producto = Validacion()
        self.control = self.validar_producto.validacion_interna(nombre)
        if self.control == False:
            return "Producto no válido"
        else:
            self.cursor = self.con.cursor()
            self.datos_producto = (
                nombre,
                precio,
                fecha_vencimiento,
                laboratorio,
                codigo_producto,
            )
            self.sql = """INSERT INTO productos (nombre, precio, fecha_vencimiento, laboratorio, codigo_producto)
                        VALUES(?,?,?,?,?);"""
            self.cursor.execute(self.sql, self.datos_producto)
            self.con.commit()
            resultado = self.datos_producto
            return resultado

    @baja_decorador
    def baja(self, id_producto):
        self.con = base1.crear_base()
        self.cursor = self.con.cursor()
        self.datos_producto = (id_producto,)
        self.sql = """DELETE FROM productos WHERE id_producto=?;"""
        self.cursor.execute(self.sql, self.datos_producto)
        self.con.commit()
        return "Producto eliminado correctamente"

    @consulta_decorador
    def buscar(self, nombre):
        self.con = base1.crear_base()
        self.cursor = self.con.cursor()
        self.data = (nombre,)
        self.sql = """SELECT * FROM productos WHERE nombre=?;"""
        self.cursor.execute(self.sql, self.data)
        self.con.commit()
        self.resultados = self.cursor.fetchall()
        return self.resultados

    @actualizar_decorador
    def modificar(
        self, nombre, precio, fecha_vencimiento, laboratorio, codigo, id_producto
    ):
        self.con = base1.crear_base()
        self.cursor = self.con.cursor()
        self.datos_producto = (
            nombre,
            precio,
            fecha_vencimiento,
            laboratorio,
            codigo,
            id_producto,
        )
        sql = """UPDATE productos SET nombre=?, precio=?, fecha_vencimiento=?,
                laboratorio=?, codigo_producto=?
                WHERE id_producto=?;"""
        self.cursor.execute(sql, self.datos_producto)
        self.con.commit()
        return "Producto modificado correctamente"


if __name__ == "__main__":
    op = Crud()
    resultado = op.mostrar_stock()
    print(resultado)
