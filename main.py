"""FinEdu SGA: Sistema de Gestión de Educación Financiera (menú de consola)."""

from mysql.connector import Error as ErrorBD

from modelos.calificacion import Calificacion
from modelos.curso import Curso
from modelos.docente import Docente
from modelos.estudiante import Estudiante
from modelos.tema_financiero import TEMAS_PREDEFINIDOS, TemaFinanciero
from servicios.curso_repositorio import CursoRepositorio
from servicios.docente_repositorio import DocenteRepositorio
from servicios.estudiante_repositorio import EstudianteRepositorio
from servicios.gestor_cursos import GestorCursos
from servicios.gestor_estudiantes import GestorEstudiantes
from servicios.matricula_repositorio import MatriculaRepositorio


def leer_texto(mensaje):
    """Pide un texto al usuario."""
    return input(mensaje).strip()


def leer_opcion(mensaje, minimo, maximo):
    """Pide un entero dentro de un rango y repite hasta que sea válido."""
    while True:
        try:
            valor = int(input(mensaje))
        except ValueError:
            print("Ingrese un número entero.")
            continue
        if minimo <= valor <= maximo:
            return valor
        print(f"Elija un número entre {minimo} y {maximo}.")


def leer_numero(mensaje):
    """Pide un número decimal (acepta coma o punto) y repite hasta que sea válido."""
    while True:
        try:
            return float(input(mensaje).replace(",", "."))
        except ValueError:
            print("Ingrese un número, por ejemplo 4.5")


def ejecutar_seguro(accion):
    """Ejecuta una acción del menú sin dejar que un error cierre el programa."""
    try:
        accion()
    except ValueError as error:
        print(f"Dato inválido: {error}")
    except ConnectionError as error:
        print(error)
    except ErrorBD as error:
        print(f"Error de base de datos: {error}")


def ciclo_menu(titulo, acciones):
    """Muestra un submenú en bucle. acciones: lista de (texto, función)."""
    while True:
        print(f"\n=== {titulo} ===")
        for numero, (texto, _) in enumerate(acciones, start=1):
            print(f"{numero}. {texto}")
        print("0. Volver")
        opcion = leer_opcion("Opción: ", 0, len(acciones))
        if opcion == 0:
            return
        ejecutar_seguro(acciones[opcion - 1][1])


class Aplicacion:
    """Une los gestores (memoria) con los repositorios (MySQL)."""

    def __init__(self):
        self.gestor_estudiantes = GestorEstudiantes()
        self.gestor_cursos = GestorCursos()
        self.docentes = {}
        self.repo_estudiantes = EstudianteRepositorio()
        self.repo_docentes = DocenteRepositorio()
        self.repo_cursos = CursoRepositorio()
        self.repo_matriculas = MatriculaRepositorio()

    def cargar_datos(self):
        """Carga desde MySQL todo lo que ya estaba guardado."""
        for estudiante in self.repo_estudiantes.listar_todos():
            self.gestor_estudiantes.registrar(estudiante)
        self.docentes = {d.get_identificacion(): d for d in self.repo_docentes.listar_todos()}
        cursos = self.repo_cursos.listar_todos(self.docentes)
        for curso in cursos:
            self.gestor_cursos.registrar_curso(curso)
        estudiantes = {e.get_identificacion(): e for e in self.gestor_estudiantes.listar()}
        por_codigo = {c.get_codigo(): c for c in cursos}
        for matricula in self.repo_matriculas.listar_todos(estudiantes, por_codigo):
            self.gestor_cursos.cargar_matricula(matricula)
        for estudiante in estudiantes.values():
            self.gestor_cursos.recalcular_promedio(estudiante)

    # ---------- Estudiantes ----------
    def registrar_estudiante(self):
        """Opción: registrar un estudiante."""
        estudiante = Estudiante(
            leer_texto("Identificación: "),
            leer_texto("Nombre: "),
            leer_texto("Email: "),
            leer_texto("Código: "),
            leer_texto("Programa o colegio (opcional): "),
        )
        self.gestor_estudiantes.registrar(estudiante)
        try:
            self.repo_estudiantes.guardar(estudiante)
        except (ErrorBD, ConnectionError):
            self.gestor_estudiantes.eliminar(estudiante.get_identificacion())
            raise
        print("Estudiante registrado.")

    def listar_estudiantes(self):
        """Opción: listar estudiantes."""
        estudiantes = self.gestor_estudiantes.listar()
        if not estudiantes:
            print("No hay estudiantes registrados.")
        for estudiante in estudiantes:
            print(estudiante.mostrar_info())

    def buscar_estudiante(self):
        """Opción: buscar un estudiante por identificación."""
        estudiante = self.gestor_estudiantes.buscar_por_id(leer_texto("Identificación: "))
        print(estudiante.mostrar_info() if estudiante else "No se encontró el estudiante.")

    def eliminar_estudiante(self):
        """Opción: eliminar un estudiante y sus matrículas."""
        identificacion = leer_texto("Identificación a eliminar: ")
        if self.gestor_estudiantes.buscar_por_id(identificacion) is None:
            raise ValueError("No existe un estudiante con esa identificación")
        self.repo_estudiantes.eliminar(identificacion)
        self.gestor_estudiantes.eliminar(identificacion)
        self.gestor_cursos.eliminar_matriculas_de(identificacion)
        print("Estudiante eliminado.")

    # ---------- Cursos ----------
    def registrar_docente(self):
        """Opción: registrar un docente."""
        docente = Docente(
            leer_texto("Identificación: "),
            leer_texto("Nombre: "),
            leer_texto("Email: "),
            leer_texto("Especialidad: "),
            leer_texto("Título (opcional): "),
        )
        if docente.get_identificacion() in self.docentes:
            raise ValueError("Ya existe un docente con esa identificación")
        self.repo_docentes.guardar(docente)
        self.docentes[docente.get_identificacion()] = docente
        print("Docente registrado.")

    def elegir_tema(self):
        """Muestra los temas disponibles y devuelve el elegido."""
        nombres = list(TEMAS_PREDEFINIDOS)
        for numero, nombre in enumerate(nombres, start=1):
            print(f"{numero}. {nombre} - {TEMAS_PREDEFINIDOS[nombre]}")
        return TemaFinanciero.desde_nombre(nombres[leer_opcion("Tema: ", 1, len(nombres)) - 1])

    def crear_curso(self):
        """Opción: crear un curso."""
        curso = Curso(
            leer_texto("Código (ej. FIN-106): "),
            leer_texto("Nombre: "),
            leer_opcion("Créditos (1-10): ", 1, 10),
            leer_opcion("Cupo máximo (1-100): ", 1, 100),
        )
        curso.set_tema(self.elegir_tema())
        self.gestor_cursos.registrar_curso(curso)
        try:
            self.repo_cursos.guardar(curso)
        except (ErrorBD, ConnectionError):
            self.gestor_cursos.eliminar_curso(curso.get_codigo())
            raise
        print("Curso creado.")

    def asignar_docente(self):
        """Opción: asignar un docente a un curso."""
        curso = self.gestor_cursos.buscar_curso(leer_texto("Código del curso: "))
        docente = self.docentes.get(leer_texto("Identificación del docente: "))
        if curso is None or docente is None:
            raise ValueError("El curso o el docente no existen")
        curso.asignar_docente(docente)
        self.repo_cursos.guardar(curso)
        print("Docente asignado.")

    def listar_cursos(self):
        """Opción: listar cursos con sus cupos."""
        for curso in self.gestor_cursos.listar_cursos():
            libres = self.gestor_cursos.cupos_disponibles(curso)
            print(f"{curso.resumen()} | Cupos libres: {libres}")

    # ---------- Matrículas ----------
    def buscar_matricula(self):
        """Pide estudiante y curso y devuelve la matrícula (o lanza ValueError)."""
        id_estudiante = leer_texto("Identificación del estudiante: ")
        codigo = leer_texto("Código del curso: ")
        matricula = self.gestor_cursos.buscar_matricula(id_estudiante, codigo)
        if matricula is None:
            raise ValueError("Ese estudiante no está matriculado en ese curso")
        return matricula

    def matricular(self):
        """Opción: matricular un estudiante en un curso."""
        identificacion = leer_texto("Identificación del estudiante: ")
        estudiante = self.gestor_estudiantes.buscar_por_id(identificacion)
        if estudiante is None:
            raise ValueError("No existe un estudiante con esa identificación")
        self.listar_cursos()
        matricula = self.gestor_cursos.matricular(estudiante, leer_texto("Código del curso: "))
        try:
            self.repo_matriculas.guardar(matricula)
        except (ErrorBD, ConnectionError):
            self.gestor_cursos.eliminar_matricula(matricula)
            raise
        print("Matrícula realizada.")

    def registrar_calificacion(self):
        """Opción: registrar una nota."""
        matricula = self.buscar_matricula()
        actividad = leer_texto("Nombre de la actividad: ")
        nota = leer_numero("Nota (0.0 a 5.0): ")
        calificacion = Calificacion(actividad, nota)  # valida antes de tocar la BD
        self.repo_matriculas.agregar_calificacion(matricula.get_id(), calificacion)
        self.gestor_cursos.registrar_calificacion(matricula, actividad, nota)
        print(f"Nota guardada. Promedio del curso: {matricula.promedio():.2f}")

    def ver_matriculas_estudiante(self):
        """Opción: ver las matrículas de un estudiante."""
        matriculas = self.gestor_cursos.matriculas_de(leer_texto("Identificación: "))
        if not matriculas:
            print("Ese estudiante no tiene matrículas.")
        for matricula in matriculas:
            print(
                f"{matricula.get_curso().get_nombre()} | Promedio: "
                f"{matricula.promedio():.2f} | {matricula.estado()}"
            )

    def emitir_certificado(self):
        """Opción: emitir un certificado."""
        print(self.buscar_matricula().emitir_certificado().generar_texto())

    # ---------- Reportes ----------
    def reporte_promedios(self):
        """Reporte: promedio general por estudiante."""
        for estudiante in self.gestor_estudiantes.listar():
            cantidad = len(self.gestor_cursos.matriculas_de(estudiante.get_identificacion()))
            print(
                f"{estudiante.get_nombre()}: promedio {estudiante.get_promedio():.2f} "
                f"({cantidad} curso(s))"
            )

    def reporte_cupos(self):
        """Reporte: matriculados y cupos libres por curso."""
        for curso in self.gestor_cursos.listar_cursos():
            usados = self.gestor_cursos.matriculados_en(curso.get_codigo())
            print(f"{curso.get_codigo()} {curso.get_nombre()}: {usados}/{curso.get_cupo_maximo()}")

    def reporte_estados(self):
        """Reporte: estado de todas las matrículas."""
        for matricula in self.gestor_cursos.listar_matriculas():
            print(
                f"{matricula.get_estudiante().get_nombre()} - "
                f"{matricula.get_curso().get_nombre()}: {matricula.estado()}"
            )


def menu_principal(app):
    """Menú principal con las 5 opciones del enunciado."""
    while True:
        print("\n===== FinEdu SGA - Educación Financiera =====")
        print("1. Estudiantes\n2. Cursos\n3. Matrículas\n4. Reportes\n5. Salir")
        opcion = leer_opcion("Opción: ", 1, 5)
        if opcion == 1:
            ciclo_menu(
                "Estudiantes",
                [
                    ("Registrar estudiante", app.registrar_estudiante),
                    ("Listar estudiantes", app.listar_estudiantes),
                    ("Buscar por identificación", app.buscar_estudiante),
                    ("Eliminar estudiante", app.eliminar_estudiante),
                ],
            )
        elif opcion == 2:
            ciclo_menu(
                "Cursos",
                [
                    ("Registrar docente", app.registrar_docente),
                    ("Crear curso", app.crear_curso),
                    ("Asignar docente a curso", app.asignar_docente),
                    ("Listar cursos", app.listar_cursos),
                ],
            )
        elif opcion == 3:
            ciclo_menu(
                "Matrículas",
                [
                    ("Matricular estudiante", app.matricular),
                    ("Registrar calificación", app.registrar_calificacion),
                    ("Ver matrículas de un estudiante", app.ver_matriculas_estudiante),
                    ("Emitir certificado", app.emitir_certificado),
                ],
            )
        elif opcion == 4:
            ciclo_menu(
                "Reportes",
                [
                    ("Promedio por estudiante", app.reporte_promedios),
                    ("Cupos por curso", app.reporte_cupos),
                    ("Estado de las matrículas", app.reporte_estados),
                ],
            )
        else:
            print("¡Hasta pronto!")
            break


def main():
    """Carga los datos desde MySQL y abre el menú."""
    app = Aplicacion()
    try:
        app.cargar_datos()
    except (ErrorBD, ConnectionError) as error:
        print(f"No se pudieron cargar los datos: {error}")
        print("Revise que MySQL esté encendido y que ejecutó database/sga_universidad.sql")
        return
    try:
        menu_principal(app)
    except (KeyboardInterrupt, EOFError):
        print("\nPrograma finalizado.")


if __name__ == "__main__":
    main()
