class Profesor:
    def __init__(self, num_empleado, nombre, apellidos, especialidad, correo, materias_imparte, aula, escuela):
        self.num_empleado = num_empleado
        self.nombre = nombre
        self.apellidos = apellidos
        self.especialidad = especialidad
        self.correo = correo
        self.materias_imparte = materias_imparte
        self.aula = aula
        self.escuela = escuela 

    def mostrar_datos(self):
        print("número de empleado:", self.num_empleado)
        print("nombre:", self.nombre)
        print("apellidos:", self.apellidos)
        print("especialidad:", self.especialidad)
        print("correo:", self.correo)
        print("materias que imparte:", self.materias_imparte)
        print("aula:", self.aula)
        print("--- ESCUELA DONDE TRABAJA ---")
        self.escuela.mostrar_datos() 