from persona import Persona
from acceso_persona import AccesoPersona
from estudiante import Estudiante
from curso import Curso

def main():
    print("=== Punto 1 y 2 ===")
    persona1 = Persona("Juan", 30)
    persona1.mostrar_info()

    print("\n=== Punto 3, 4 y 5 ===")
    # Usando AccesoPersona para mostrar información
    AccesoPersona.mostrar_info_persona(persona1)

    # Modificando la edad con setter
    persona1.set_edad(35)
    print("Después de cambiar la edad:")
    AccesoPersona.mostrar_info_persona(persona1)

    print("\n=== Punto 6 y 7 ===")
    estudiante1 = Estudiante("Ana", 20, "10mo")
    estudiante1.mostrar_info()

    print("\n=== Punto 8 ===")
    curso1 = Curso("Matemáticas")
    curso1.inscribir_estudiante(estudiante1)
    curso1.listar_estudiantes()

if __name__ == "__main__":
    main()