class Calificación:
    def __init__(self, materia, idcalificacion, alumno, examenfinal, calificacionfinal, parciales):
        self.materia = materia
        self.idcalificacion = idcalificacion
        self.alumno = alumno  
        self.examenfinal = examenfinal
        self.calificacionfinal = calificacionfinal
        self.parciales = parciales

    def mostrar_datos(self):
        print("materia:", self.materia)
        print("id de calificación:", self.idcalificacion)
        print("examen final:", self.examenfinal)
        print("calificación final:", self.calificacionfinal)
        print("parciales:", self.parciales)
        print("--- Datos del Alumno Asignado ---")
        self.alumno.mostrar_datos()