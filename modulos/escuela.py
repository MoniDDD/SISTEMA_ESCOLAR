class Escuela:
    def __init__(self, clave_escuela, nombre, direccion, telefono, nivel_educativo):
        self.clave_escuela = clave_escuela
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono
        self.nivel_educativo = nivel_educativo

    def mostrar_datos(self):
        print("clave de la escuela:", self.clave_escuela)
        print("nombre:", self.nombre)
        print("dirección:", self.direccion)
        print("teléfono:", self.telefono)
        print("nivel educativo:", self.nivel_educativo)