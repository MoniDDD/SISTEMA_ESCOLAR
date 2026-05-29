class Usuario:
    def __init__(self, nombre, apellidos, especialidad):
        self.nombre = nombre
        self.apellidos = apellidos
        self.especialidad = especialidad

    def mostrar_datos(self):
        print("nombre:", self.nombre)
        print("apellidos:", self.apellidos)
        print("especialidad:", self.especialidad)