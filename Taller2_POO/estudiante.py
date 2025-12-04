# estudiante.py
from persona import Persona

class Estudiante(Persona):
    def __init__(self, nombre, edad, grado):
        super().__init__(nombre, edad)
        self.__grado = grado

    def get_grado(self):
        return self.__grado

    def mostrar_info(self):
        # Sobrescribimos el método para incluir el grado
        print(f"Nombre: {self.get_nombre()}, Edad: {self.get_edad()}, Grado: {self.__grado}")