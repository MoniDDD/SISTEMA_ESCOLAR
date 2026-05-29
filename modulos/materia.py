class Materia:
    def __init__(self, clave_materia, nombre, creditos, semestre, carrera, profesor_asignado):
        self.clave_materia = clave_materia
        self.nombre = nombre
        self.creditos = creditos
        self.semestre = semestre
        self.carrera = carrera
        self.profesor_asignado = profesor_asignado 

    def mostrar_datos(self):
        print("clave de la materia:", self.clave_materia)
        print("nombre:", self.nombre)
        print("créditos:", self.creditos)
        print("semestre:", self.semestre)
        print("carrera:", self.carrera)
        print("--- Profesor que imparte ---")
        self.profesor_asignado.mostrar_datos()  