# FinEdu SGA — Sistema de Gestión de Educación Financiera

Proyecto Final Integrador de **Programación I** — Universidad Libre, Seccional Pereira.
Programa de consola en Python 3 + MySQL para gestionar estudiantes, docentes, cursos de
educación financiera (presupuesto, ahorro, crédito, inversión, seguridad) y matrículas con notas.

## Integrantes
- Manuel Campuzano 
- Isabella Castro
- Santiago Fajardo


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
