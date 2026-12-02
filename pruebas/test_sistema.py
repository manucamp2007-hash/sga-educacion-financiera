"""Pruebas unitarias del sistema FinEdu SGA (ejecutar: pytest pruebas/ -v)."""

import pytest

from modelos.calificacion import Calificacion
from modelos.curso import Curso
from modelos.docente import Docente
from modelos.estudiante import Estudiante
from modelos.matricula import Matricula
from modelos.persona import Persona
from servicios.gestor_cursos import GestorCursos
from servicios.gestor_estudiantes import GestorEstudiantes


def crear_estudiante(identificacion="EST001"):
    """Estudiante de prueba."""
    return Estudiante(identificacion, "Ana Ruiz", "ana@correo.com", "FIN-EST-01")


def test_estudiante_valido():
    est = crear_estudiante()
    assert est.get_nombre() == "Ana Ruiz"
    assert est.get_promedio() == 0.0


def test_nombre_vacio_lanza_error():
    with pytest.raises(ValueError):
        Estudiante("EST002", "   ", "ana@correo.com", "FIN-EST-02")


def test_email_invalido_lanza_error():
    est = crear_estudiante()
    with pytest.raises(ValueError):
        est.set_email("correo-sin-arroba")


def test_persona_es_abstracta():
    with pytest.raises(TypeError):
        Persona(
            "P1", "Alguien", "alguien@correo.com"
        )  # pylint: disable=abstract-class-instantiated


@pytest.mark.parametrize("nota", [6.0, -0.1, "cinco"])
def test_calificacion_invalida(nota):
    with pytest.raises(ValueError):
        Calificacion("Quiz de ahorro", nota)


def test_promedio_correcto():
    mat = Matricula(crear_estudiante(), Curso("FIN-101", "Presupuesto"))
    mat.agregar_calificacion("Parcial", 4.0)
    mat.agregar_calificacion("Final", 5.0)
    assert mat.promedio() == 4.5
    assert mat.estado() == "Aprobado"


def test_mostrar_info_polimorfismo():
    est = crear_estudiante()
    doc = Docente("DOC001", "Laura Mejía", "laura@correo.com", "Finanzas personales")
    assert est.mostrar_info() != doc.mostrar_info()
    assert "Estudiante" in est.mostrar_info()
    assert "Docente" in doc.mostrar_info()


def test_asociacion_curso_docente():
    doc = Docente("DOC001", "Laura Mejía", "laura@correo.com", "Finanzas personales")
    curso = Curso("FIN-101", "Presupuesto")
    curso.asignar_docente(doc)
    assert curso.get_docente() is doc
    assert curso in doc.get_cursos()


def test_gestor_estudiantes_no_permite_repetidos():
    gestor = GestorEstudiantes()
    gestor.registrar(crear_estudiante())
    with pytest.raises(ValueError):
        gestor.registrar(crear_estudiante())


def test_cupo_lleno_lanza_error():
    gestor = GestorCursos()
    gestor.registrar_curso(Curso("FIN-101", "Presupuesto", 2, 1))
    gestor.matricular(crear_estudiante("EST001"), "FIN-101")
    with pytest.raises(ValueError):
        gestor.matricular(crear_estudiante("EST002"), "FIN-101")


def test_promedio_general_del_estudiante():
    gestor = GestorCursos()
    gestor.registrar_curso(Curso("FIN-101", "Presupuesto"))
    est = crear_estudiante()
    mat = gestor.matricular(est, "FIN-101")
    gestor.registrar_calificacion(mat, "Quiz", 3.0)
    gestor.registrar_calificacion(mat, "Taller", 4.0)
    assert est.get_promedio() == 3.5


def test_certificado_solo_si_aprobo():
    mat = Matricula(crear_estudiante(), Curso("FIN-101", "Presupuesto"))
    mat.agregar_calificacion("Quiz", 2.0)
    with pytest.raises(ValueError):
        mat.emitir_certificado()
