from tkinter import StringVar, DoubleVar, Label, Entry, Button, W, ttk
from tkcalendar import Calendar
from modelo import Crud
from tkinter.messagebox import showinfo
import socket
from observador import *

class VistaPrincipal:
    def __init__(self, ventana):
        self.cliente_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.cliente_socket.connect(("localhost", 12345))
        self.master = ventana
        self.objeto1 = Crud()
        self.titulo = StringVar()
        self.varproducto = StringVar()
        self.varprecio = DoubleVar()
        self.varfecha = StringVar()
        self.varlab = StringVar()
        self.varcodigo = StringVar()
        # OBS
        self.observer_a = ConcreteObserverA()
        self.objeto1.agregar_observador(self.observer_a)
        # Configuración de color y del título de la aplicación
        self.master.configure(bg="lightgreen")
        self.titulo = Label(
            self.master,
            text="Sistema de ABMC de Farmacia",
            bg="lightgreen",
            width=70,
            fg="white",
            font="Helvetica 15 bold",
        )
        self.titulo.grid(row=1, column=0, columnspan=10)
        # Etiquetas de la aplicación
        self.producto = Label(
            self.master,
            text="Nombre del Producto",
            bg="lightgreen",
            width=50,
            anchor=W,
            padx=1,
            pady=5,
        )
        self.producto.grid(row=3, column=1)
        self.precio = Label(
            self.master,
            text="Precio del Producto",
            bg="lightgreen",
            width=50,
            anchor=W,
            padx=1,
            pady=5,
        )
        self.precio.grid(row=4, column=1)
        self.fecha = Label(
            self.master,
            text="Fecha de Caducidad del producto",
            bg="lightgreen",
            width=50,
            anchor=W,
            padx=1,
            pady=5,
        )
        self.fecha.grid(row=5, column=1)
        self.lab = Label(
            self.master,
            text="Laboratorio del producto",
            bg="lightgreen",
            width=50,
            anchor=W,
            padx=1,
            pady=5,
        )
        self.lab.grid(row=6, column=1)
        self.codigo = Label(
            self.master,
            text="Código  del producto",
            bg="lightgreen",
            width=50,
            anchor=W,
            padx=1,
            pady=5,
        )
        self.codigo.grid(row=7, column=1)
        # Control de entradas de datos por teclado de la aplicación
        self.entrynombre = Entry(self.master, textvariable=self.varproducto, width=30)
        self.entrynombre.grid(row=3, column=2)
        self.entryprecio = Entry(self.master, textvariable=self.varprecio, width=30)
        self.entryprecio.grid(row=4, column=2)
        self.entryfecha = Entry(self.master, textvariable=self.varfecha, width=30)
        self.entryfecha.grid(row=5, column=2)
        self.entrylab = Entry(self.master, textvariable=self.varlab, width=30)
        self.entrylab.grid(row=6, column=2)
        self.entrycodigo = Entry(self.master, textvariable=self.varcodigo, width=30)
        self.entrycodigo.grid(row=7, column=2)
        # Botones de la aplicación
        self.boton_a = Button(
            self.master, text="Alta", command=lambda: self.vista_alta()
        )
        self.boton_a.grid(row=8, column=0, padx=30, pady=30)
        self.boton_b = Button(
            self.master, text="Baja", command=lambda: self.vista_baja()
        )
        self.boton_b.grid(row=8, column=1, padx=10, pady=10)
        self.boton_bus = Button(
            self.master, text="Consultas", command=lambda: self.vista_buscar()
        )
        self.boton_bus.grid(row=8, column=2, padx=10, pady=10)
        self.boton_m = Button(
            self.master, text="Modificar", command=lambda: self.vista_modificar()
        )
        self.boton_m.grid(row=8, column=5, padx=50, pady=50)
        self.boton_s = Button(
            self.master, text="Seleccionar", command=lambda: self.vista_seleccionar()
        )
        self.boton_s.grid(row=8, column=4, padx=30, pady=30)
        self.limpiar_campos()

        self.tree = ttk.Treeview(self.master)
        self.tree["columns"] = ("col1", "col2", "col3", "col4", "col5")
        self.tree.column("#0", width=230, minwidth=230, anchor=W)
        self.tree.heading("#0", text="Id", anchor=W)
        self.tree.column("col1", width=230, minwidth=230, anchor=W)
        self.tree.heading("col1", text="Nombre del Producto", anchor=W)
        self.tree.column("col2", width=230, minwidth=230, anchor=W)
        self.tree.heading("col2", text="Precio", anchor=W)
        self.tree.column("col3", width=230, minwidth=230, anchor=W)
        self.tree.heading("col3", text="Fecha de Caducidad", anchor=W)
        self.tree.column("col4", width=230, minwidth=230, anchor=W)
        self.tree.heading("col4", text="Laboratorio", anchor=W)
        self.tree.column("col5", width=230, minwidth=230, anchor=W)
        self.tree.heading("col5", text="Código", anchor=W)

        # Configuración de las filas de la ventana
        self.master.rowconfigure(0, weight=1)
        self.master.rowconfigure(1, weight=1)
        self.master.rowconfigure(2, weight=1)
        self.master.rowconfigure(3, weight=1)
        self.master.rowconfigure(4, weight=1)
        self.master.rowconfigure(5, weight=1)
        self.master.rowconfigure(6, weight=1)
        self.master.rowconfigure(7, weight=1)
        self.master.rowconfigure(8, weight=1)
        self.master.rowconfigure(9, weight=2)

        # Calendario
        self.calendario = Calendar(
            ventana,
            selectmode="day",
            background="black",
            selectbackground="blue",
            normalbackground="pink",
            weekendbackground="yellow",
            othermonthbackground="red",
            othermonthwebackground="green",
        )
        self.calendario.grid(row=3, column=4, rowspan=4)
        self.aceptar = Button(
            self.master,
            text="Aceptar",
            command=self.elegir_fecha,
            bg="black",
            fg="white",
        )
        self.aceptar.grid(row=7, column=4)
        self.tree.grid(column=0, row=9, columnspan=6, padx=20, pady=20, sticky="nsew")

    def elegir_fecha(
        self,
    ):
        fecha_calendario = self.calendario.get_date()
        self.varfecha.set(fecha_calendario)

    def limpiar_campos(
        self,
    ):
        self.varproducto.set("")
        self.varprecio.set("")
        self.varfecha.set("")
        self.varlab.set("")
        self.varcodigo.set("")

    def vista_mostrar_stock(
        self,
    ):
        self.items = self.tree.get_children()
        for self.item in self.items:
            self.tree.delete(self.item)
        nuevos_items = self.objeto1.mostrar_stock()
        for row in nuevos_items:
            self.tree.insert("", "end", text=row[0], values=row[1:])

    def vista_alta(
        self,
    ):
        self.retorno = self.objeto1.alta(
            self.varproducto.get(),
            self.varprecio.get(),
            self.varfecha.get(),
            self.varlab.get(),
            self.varcodigo.get(),
        )
        if self.retorno != "":
            self.vista_mostrar_stock()
            self.limpiar_campos()
            showinfo("INFO", "Producto agregado correctamente")
            self.cliente_socket.send(
                f"Producto agregado correctamente: {self.retorno}".encode()
            )
            self.objeto1.notificar_observadores("Alta de producto", self.retorno)
            return self.retorno
        else:
            showinfo("INFO", "Nombre no válido. Intente nuevamente")
            self.vista_mostrar_stock()

    def vista_baja(
        self,
    ):
        self.item = self.tree.selection()
        self.id_producto = self.tree.item(self.item)["text"]
        self.objeto1.baja(self.id_producto)
        self.tree.delete(self.item)
        self.vista_mostrar_stock()
        self.objeto1.notificar_observadores("Producto eliminado", self.id_producto)
        showinfo("INFO", "Producto eliminado correctamente")
        self.limpiar_campos()

    def vista_buscar(
        self,
    ):
        self.items = self.tree.get_children()
        for self.item in self.items:
            self.tree.delete(self.item)
        self.nombre = self.varproducto.get()
        self.resultados = self.objeto1.buscar(self.nombre)
        for row in self.resultados:
            self.tree.insert("", "end", text=row[0], values=row[1:])

    def vista_seleccionar(
        self,
    ):
        self.item = self.tree.selection()
        self.valores = self.tree.item(self.item)["values"]
        nombre = self.valores[0]
        precio = self.valores[1]
        fecha_vencimiento = self.valores[2]
        laboratorio = self.valores[3]
        codigo = self.valores[4]
        self.varproducto.set(nombre)
        self.varprecio.set(precio)
        self.varfecha.set(fecha_vencimiento)
        self.varlab.set(laboratorio)
        self.varcodigo.set(codigo)

    def vista_modificar(
        self,
    ):
        self.item = self.tree.selection()
        self.id_producto = int(self.tree.item(self.item)["text"])
        nombre = self.varproducto.get()
        precio = self.varprecio.get()
        fecha_vencimiento = self.varfecha.get()
        laboratorio = self.varlab.get()
        codigo = self.varcodigo.get()
        self.objeto1.modificar(
            nombre, precio, fecha_vencimiento, laboratorio, codigo, self.id_producto
        )
        self.objeto1.notificar_observadores("Producto modificado", self.id_producto)
        self.vista_mostrar_stock()
        showinfo("INFO", "Producto actualizado correctamente")
        self.limpiar_campos()
