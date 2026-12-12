# Gestión de Tareas - Arquitectura Hexagonal

## Descripción
Aplicación básica de gestión de tareas desarrollada en Python utilizando arquitectura hexagonal (Ports and Adapters).

## Funcionalidades
- Registrar tareas.
- Consultar todas las tareas.
- Cambiar el estado entre pendiente y completada.
- Eliminar tareas.

## Estructura del proyecto
- **Domain:** contiene las entidades y reglas del sistema.
- **Application:** contiene los casos de uso.
- **Ports:** define las interfaces de entrada y salida.
- **Adapters:** contiene los adaptadores de consola y almacenamiento.
- **Main:** conecta los componentes de la aplicación.

## Requisitos
- Python 3.10 o superior.

## Ejecución
1. Descargar o clonar el repositorio.
2. Abrir una terminal dentro de la carpeta `GestionTareas_Hexagonal`.
3. Ejecutar:
python main.py

## Almacenamiento
Las tareas se guardan temporalmente en una lista en memoria. Al cerrar el programa, los datos se pierden.