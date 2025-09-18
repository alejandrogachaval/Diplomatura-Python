class Observador:
    def update(self):
        raise NotImplementedError("Delegación de actualización")


class ConcreteObserverA(Observador):
    def update(self, accion, dato):
        print("Actualización dentro de ObservadorConcretoA")
        print("----------------------------------------------")
        print(f"Se ha ejecutado {accion} con los datos: {dato}")

class ConcreteObserverB(Observador):
    def update(self, *args):
        print("Actualización dentro de ObservadorConcretoB")
        print("Aquí están los parámetros: ", args)
