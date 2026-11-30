# Gestor de temporada de la liga de videojuegos (LIGA-04)

Aplicación modular en Python para analizar los resultados de temporada, rachas de victorias, cálculo iterativo/recursivo de puntos y simulación de jornadas del equipo **LIGA-04 · Cometas de San Juan**.

## Autores
- **Alumno A:** Pablo Morales Gabarrón
- **Alumno B:** Ricardo Palomares Viseras

## Estructura del proyecto
```text
liga-04/
├── main.py                  # Datos del equipo, menú y opciones
├── entrada.py               # Validación de entrada por consola
├── calculos/
│   ├── __init__.py
│   ├── puntuacion.py        # Cálculos individuales de partida y objetivo
│   └── temporada.py         # Cálculos agregados, recursividad y simulación
├── test_puntuacion.py       # Pruebas unitarias de puntuacion.py
├── test_temporada.py        # Pruebas unitarias de temporada.py
├── requirements.txt         # Dependencias (pytest)
├── Dockerfile               # Imagen de contenedor con ejecución de pruebas
└── README.md