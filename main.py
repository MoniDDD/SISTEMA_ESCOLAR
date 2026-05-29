from modulos.escuela import Escuela
print("          DATOS DE LA INSTITUCIÓN       ")
escuela1 = Escuela("24DIT0018K", "Instituto Tecnológico de SLP", "Av. Tecnológico", "4448182136", "Superior")
escuela1.mostrar_datos()
print()
from modulos.usuario import Usuario
print("          DATOS DE CONTROL DE USUARIO   ")
usuario1 = Usuario("Itzel", "Monserrat", "Ingeniería en Sistemas Computacionales")
usuario1.mostrar_datos()
print()
from modulos.profesor import Profesor
print("          DATOS DEL PROFESOR            ")
profesor1 = Profesor("033", "Eric", "Osvaldo", "Docencia", "Ericosvaldo@gmail.com", "Física y álgebra", "B6", escuela1)
profesor1.mostrar_datos()
print()
from modulos.materia import Materia
print("          DATOS DE LA MATERIA           ")
materia1 = Materia("11", "Álgebra", "5", "2", "Ingeniería en Sistemas Computacionales", profesor1)
materia1.mostrar_datos()
print()
from modulos.alumno import Alumno
print("          DATOS DEL ALUMNO              ")
alumno1 = Alumno("Itzel", "3312", "2", escuela1)
alumno1.mostrar_datos()
print()
from modulos.calificación import Calificación
print("          CONTROL DE CALIFICACIONES     ")
calificacion1 = Calificación("Álgebra", "C001", alumno1, "50", "90", "8, 9, 7")
calificacion1.mostrar_datos()
