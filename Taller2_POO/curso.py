# curso.py
from estudiante import Estudiante

class Curso:
    def __init__(self, nombre):
        self.nombre = nombre
        self.estudiantes = []

    def inscribir_estudiante(self, estudiante):
        self.estudiantes.append(estudiante)
        print(f"Estudiante {estudiante.get_nombre()} inscrito en el curso {self.nombre}.")

    def listar_estudiantes(self):
        print(f"Estudiantes en el curso {self.nombre}:")
        for estudiante in self.estudiantes:
            estudiante.mostrar_info()