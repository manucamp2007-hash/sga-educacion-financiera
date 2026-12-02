-- FinEdu SGA: Sistema de Gestión de Educación Financiera
-- Ejecutar completo en MySQL Workbench (MySQL 8.0.16 o superior por el CHECK).
SET NAMES utf8mb4;
CREATE DATABASE IF NOT EXISTS sga_universidad
CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE sga_universidad;

CREATE TABLE IF NOT EXISTS estudiantes (
    id VARCHAR(20) PRIMARY KEY,
    nombre VARCHAR(120) NOT NULL,
    email VARCHAR(120) NOT NULL,
    codigo VARCHAR(30) NOT NULL,
    programa VARCHAR(120)
);

CREATE TABLE IF NOT EXISTS docentes (
    id VARCHAR(20) PRIMARY KEY,
    nombre VARCHAR(120) NOT NULL,
    email VARCHAR(120) NOT NULL,
    especialidad VARCHAR(120),
    titulo VARCHAR(80)
);

CREATE TABLE IF NOT EXISTS cursos (
    codigo VARCHAR(20) PRIMARY KEY,
    nombre VARCHAR(120) NOT NULL,
    creditos INT DEFAULT 3,
    cupo_maximo INT DEFAULT 30,
    docente_id VARCHAR(20),
    tema VARCHAR(80),
    FOREIGN KEY (docente_id) REFERENCES docentes(id)
);

CREATE TABLE IF NOT EXISTS matriculas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    estudiante_id VARCHAR(20) NOT NULL,
    curso_codigo VARCHAR(20) NOT NULL,
    FOREIGN KEY (estudiante_id) REFERENCES estudiantes(id),
    FOREIGN KEY (curso_codigo) REFERENCES cursos(codigo),
    UNIQUE KEY uq_mat (estudiante_id, curso_codigo)
);

CREATE TABLE IF NOT EXISTS calificaciones (
    id INT AUTO_INCREMENT PRIMARY KEY,
    matricula_id INT NOT NULL,
    actividad VARCHAR(80) NOT NULL,
    nota DECIMAL(3,2) NOT NULL,
    CONSTRAINT chk_nota CHECK (nota >= 0.0 AND nota <= 5.0),
    FOREIGN KEY (matricula_id) REFERENCES matriculas(id) ON DELETE CASCADE
);

-- Datos de ejemplo (inventados) para poder probar el sistema desde el primer día.
-- Los temas de los cursos se inspiran en los ejes de la Estrategia Nacional de
-- Educación Económica y Financiera de Colombia (ahorro, crédito, seguridad, etc.).
INSERT IGNORE INTO docentes (id, nombre, email, especialidad, titulo) VALUES
    ('DOC001', 'Laura Mejía', 'laura.mejia@finedu.test', 'Finanzas personales', 'Economista'),
    ('DOC002', 'Carlos Rojas', 'carlos.rojas@finedu.test', 'Ahorro e inversión', 'Administrador financiero');

INSERT IGNORE INTO cursos (codigo, nombre, creditos, cupo_maximo, docente_id, tema) VALUES
    ('FIN-101', 'Mi primer presupuesto', 2, 30, 'DOC001', 'Presupuesto'),
    ('FIN-102', 'Ahorro e interés compuesto', 3, 30, 'DOC002', 'Ahorro'),
    ('FIN-103', 'Crédito sin dolores de cabeza', 3, 25, 'DOC001', 'Crédito y deudas'),
    ('FIN-104', 'Primeros pasos en inversión', 3, 25, 'DOC002', 'Inversión'),
    ('FIN-105', 'Protégete del fraude digital', 2, 40, NULL, 'Seguridad y fraude');
