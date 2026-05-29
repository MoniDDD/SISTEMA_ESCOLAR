class Alumno:
    def __init__(self, nombre, matricula, semestre, escuela):
        self.nombre = nombre
        self.matricula = matricula
        self.semestre = semestre
        self.escuela = escuela  

    def mostrar_datos(self):
        print("nombre:", self.nombre)
        print("matricula:", self.matricula)
        print("semestre:", self.semestre)
        print("--- Pertenece a la Institución ---")
        self.escuela.mostrar_datos() 