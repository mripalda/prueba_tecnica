# Prueba Técnica

Resolución de los dos ejercicios propuestos

## Estructura del proyecto
```
prueba_between/
├── ej1/
│   └── ej1.py
├── ej2/
│   ├── app.py
│   └── requirements.txt
└── README.md
```
## Requisitos previos

- Python 3.10 o superior.
- `pip` y el módulo `venv`.

## Instalación

Desde la raíz del proyecto:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r ej2/requirements.txt
```

El Ejercicio 1 no requiere dependencias externas. El `requirements.txt` cubre únicamente el Ejercicio 2 (Flask).

## Ejercicio 1 · Funciones sobre alumnos

Script con tres funciones de utilidad: cálculo de la nota media, listado de alumnos aprobados y obtención del alumno con la nota más alta.

### Ejecución

```bash
python ej1/ej1.py
```

## Ejercicio 2 · API REST de tareas

API REST construida con Flask para gestión de tareas en memoria.

### Ejecución

```bash
python ej2/app.py
```
La API arranca en `http://localhost:5000`.