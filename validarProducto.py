import re

class Validacion():
    def __init__(self,):
        pass

    def validacion_interna(self, validar_producto):
        self.cadena = validar_producto
        self.patron = "^[A-Za-z]+(?i:[ _-][A-Za-z]+)*$"
        if (re.match(self.patron, self.cadena)):
            print("VALIDADO")
            return True
        else:
            print("NO VALIDADO")
            return False