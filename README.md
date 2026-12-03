# FinEdu SGA — Sistema de Gestión de Educación Financiera

Proyecto Final Integrador de **Programación I** — Universidad Libre, Seccional Pereira.
Programa de consola en Python 3 + MySQL para gestionar estudiantes, docentes, cursos de
educación financiera (presupuesto, ahorro, crédito, inversión, seguridad) y matrículas con notas.

## Integrantes
- Manuel Campuzano 
- Isabella Castro



## Instalación
```bash
pip install -r requirements.txt
```
1. Abra MySQL Workbench y ejecute `database/sga_universidad.sql` (crea la BD y datos de ejemplo).
2. Defina la contraseña de MySQL como variable de entorno (no se guarda en el código):
   - Windows (PowerShell): `$env:SGA_DB_PASSWORD="su_clave"`
   - Linux/Mac: `export SGA_DB_PASSWORD="su_clave"`
   - Opcionales: `SGA_DB_HOST`, `SGA_DB_USER` (por defecto `localhost` y `root`).

## Uso
```bash
python main.py            # ejecutar el sistema
pytest pruebas/ -v        # pruebas
pylint modelos/ servicios/ database/ main.py
```

## Estructura
`modelos/` (clases de dominio), `servicios/` (gestores y repositorios MySQL), `database/` (script SQL
y conexión), `pruebas/` (pytest), `diagramas/` (UML), `main.py` (menú).

## Capturas del menú
(Agregar aquí las capturas de pantalla.)


## Descripción del proyecto

FinEdu SGA es un sistema desarrollado en Python que permite gestionar información relacionada con la educación financiera dentro de un entorno académico.

## Objetivo general

Desarrollar una aplicación que facilite la gestión de información académica y financiera mediante herramientas tecnológicas.
## Tecnologías utilizadas

- Python: lenguaje principal de programación.
- MySQL: sistema de gestión de bases de datos.
- SQL: lenguaje utilizado para las consultas y estructura de la base de datos.

## Modelos del sistema

El proyecto cuenta con diferentes modelos para organizar la información:

- Persona
- Estudiante
- Docente
- Curso
- Calificación
- Certificado
- Matrícula
- Tema financiero

## Base de datos

El sistema utiliza MySQL para almacenar y organizar la información.

La carpeta database contiene los archivos relacionados con la conexión y la estructura de la base de datos.
## Funcionalidades principales

El sistema permite:
- Registrar y gestionar estudiantes.
- Administrar información de docentes.
- Gestionar cursos de educación financiera.
- Realizar matrículas.
- Registrar calificaciones.

## Gestión de estudiantes

El sistema permite administrar la información de los estudiantes, utilizando sus respectivos datos y registros académicos.
 
 ## Gestión de docentes

El módulo de docentes permite organizar la información de los profesores que participan en los procesos de educación financiera.

## Cursos de educación financiera

La aplicación contempla diferentes temas financieros:
- Presupuesto.
- Ahorro.
- Crédito.
- Inversión.
- Seguridad financiera.

## Gestión de matrículas

El sistema permite gestionar las matrículas de los estudiantes en los diferentes cursos de educación financiera.

## Gestión de calificaciones

La aplicación permite gestionar las notas asociadas a los procesos académicos de los estudiantes.


## Programación orientada a objetos

El sistema utiliza clases y objetos para representar las entidades del entorno académico, facilitando la organización y reutilización del código.


## Organización del código fuente

El proyecto distribuye sus responsabilidades en diferentes carpetas, separando los modelos, servicios, pruebas y componentes relacionados con la base de datos.git add README.md


## Validación de información

El sistema debe verificar los datos ingresados por los usuarios para mantener la coherencia de los registros académicos y evitar información incorrecta.

## Manejo de errores

La aplicación contempla el manejo de situaciones inesperadas durante la ejecución para facilitar la identificación y corrección de posibles fallos.