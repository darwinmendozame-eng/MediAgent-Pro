# MediAgent Pro

Sistema clínico inteligente por consola desarrollado en Python, enfocado en gestión de pacientes, automatización administrativa e inteligencia artificial conversacional.

---

## Estado del Proyecto

* Version: v1.0
* Python: 3.12+
* Estado: Activo
* Licencia: MIT

---

# Descripción General

MediAgent Pro es una plataforma inicial tipo CLI diseñada para evolucionar hacia un ecosistema completo de software clínico inteligente.

Actualmente permite administrar pacientes, generar reportes y usar comandos conversacionales mediante IA local.

---

# Objetivos

## Objetivo Principal

Construir una solución escalable que evolucione hacia:

* Agentes IA
* Facturación inteligente
* Gestión clínica
* Integraciones MCP
* Plataforma SaaS Web
* Google ADK Multiagentes

## Objetivos Operativos

* Centralizar información de pacientes
* Automatizar tareas repetitivas
* Generar reportes ejecutivos
* Mejorar productividad administrativa
* Preparar arquitectura empresarial

---

# Funcionalidades Actuales

## Gestión de Pacientes

* Registrar pacientes
* Buscar por documento
* Editar información
* Eliminar registros
* Listar pacientes

## IA Conversacional

Comandos naturales como:

```text
cuántos pacientes hay registrados
último paciente
mostrar pacientes
buscar paciente 12345
pacientes mayores de 30
pacientes de sura
```

## Reportes

* Exportación CSV
* Exportación PDF profesional

---

# Stack Tecnológico

* Python 3.12+
* SQLite
* Rich
* ReportLab
* Arquitectura modular

---

# Estructura del Proyecto

```text
mediagent-cli/
│── main.py
│── database.py
│── patients.py
│── assistant.py
│── reports.py
│── clinic.db
```

---

# Instalación

## Clonar repositorio

```bash
git clone <repo>
cd mediagent-cli
```

## Crear entorno virtual

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## Instalar dependencias

```bash
pip install rich reportlab
```

## Ejecutar proyecto

```bash
python main.py
```

---

# Menú Principal

```text
MEDIAGENT PRO

1. Registrar paciente
2. Listar pacientes
3. Buscar paciente
4. Editar paciente
5. Eliminar paciente
6. Salir
7. Asistente IA
```

---

# Ejemplos IA Conversacional

```text
genera reporte pdf
genera reporte pacientes
cuántos pacientes hay registrados
mostrar pacientes
buscar paciente 12345
```

---

# Archivos Generados

```text
reporte_pacientes.csv
reporte_pacientes.pdf
```

---

# Roadmap

## Fase 1

* CRUD pacientes
* Consola premium
* SQLite

## Fase 2

* IA conversacional
* Inteligencia de negocio
* Reportes CSV/PDF

## Fase 3

* Facturación inteligente
* Facturas PDF

## Fase 4

* Agenda y citas médicas

## Fase 5

* MCP Server Tools

## Fase 6

* Google ADK Multiagentes

## Fase 7

* Plataforma Web SaaS

---

# Casos de Uso

* Consultorios médicos
* IPS pequeñas
* Psicología
* Odontología
* Veterinarias
* Centros privados de salud

---

# Ventajas

* Ligero
* Escalable
* Modular
* Bajo costo inicial
* Preparado para IA
* Potencial comercial real

---

# Contribuciones

Las contribuciones, mejoras y nuevas ideas son bienvenidas.

```bash
git checkout -b feature/nueva-funcionalidad
```

---

# Licencia

MIT License.

---

# Próximo Gran Paso

Facturación Inteligente + Agentes IA Empresariales
