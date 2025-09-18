from tkinter import Tk
import vista

class VistaControlador:
    def __init__(self, root):
        self.root_controler = root
        self.objeto_vista = vista.VistaPrincipal(self.root_controler)

if __name__ == "__main__":
    ventana = Tk()
    app = VistaControlador(ventana)
    app.objeto_vista.vista_mostrar_stock()
    ventana.mainloop()