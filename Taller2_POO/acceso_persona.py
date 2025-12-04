# acceso_persona.py

class AccesoPersona:
    @staticmethod
    def mostrar_info_persona(persona):
        # Accedemos a los atributos privados mediante los getters
        print(f"Nombre: {persona.get_nombre()}, Edad: {persona.get_edad()}")