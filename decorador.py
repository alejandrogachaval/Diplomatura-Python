import datetime

def alta_decorador(func):
    def alta(*args, **kwargs):
        result = func(*args, **kwargs)
        print("Producto agregado")
        with open("inventario.txt", "a") as file:
            file.write(f"{datetime.datetime.now()}: Producto agregado {args}")
        return result
    return alta


def consulta_decorador(func):
    def consulta(*args, **kwargs):
        resultado = func(*args, **kwargs)
        print("Consulta realizada")
        with open("inventario.txt", "a") as archivo:
            archivo.write(f"{datetime.datetime.now()}: Consulta realizada {args}")
        return resultado
    return consulta


def baja_decorador(func):
    def eliminar(*args, **kwargs):
        result = func(*args, **kwargs)
        print("Producto eliminado")
        with open("inventario.txt", "a") as file:
            file.write(f"{datetime.datetime.now()}: Producto eliminado {args}")
        return result
    return eliminar


def actualizar_decorador(func):
    def actualizar(*args, **kwargs):
        result = func(*args, **kwargs)
        print("Producto modificado")
        with open("inventario.txt", "a") as file:
            file.write(f"{datetime.datetime.now()}: Producto modificado {args}")
        return result
    return actualizar