# Quiz Turístico: vuelta al mundo

Trivia de diez preguntas sobre lugares turísticos de distintos países.

## Integrantes y aportes
| Integrante | Pantalla | Backend | Frontend |
| --- | --- | --- | --- |
| Natalia | Inicio | `backend/alias.py` | `frontend/inicio.py`, `frontend/ventana.py` |
| Valentina | Juego | `backend/modelo.py` | `frontend/juego.py` |
| Karol | Resultado | `backend/historial.py` | `frontend/resultado.py` |
| Kevin | Clasificación | `backend/clasificacion.py`, `backend/preguntas.py`, `datos/preguntas.json` | `frontend/clasificacion.py` |

## Tema y lenguaje
- Tema: lugares turísticos del mundo.
- Lenguaje: Python 3.10 o superior, interfaz de escritorio con Tkinter, datos en JSON.

## Instalación, ejecución y pruebas
No requiere instalar paquetes (Tkinter viene con Python; en Linux: `sudo apt install python3-tk`).
```
python main.py               # jugar
python -m unittest -v        # pruebas automáticas
```

## Ubicación de los datos
- Preguntas: `datos/preguntas.json`.
- Historial de partidas: `datos/historial.json` (se crea al terminar la primera partida).

## Organización
- `backend/`: lógica y datos, sin interfaz (alias, preguntas y partida, historial, clasificación).
- `frontend/`: interfaz Tkinter, una pantalla por archivo, y `ventana.py` con la navegación.
- `tests/`: pruebas automáticas del backend.

## Paradigma y estructuras
(Completar: paradigma usado y por qué se eligieron listas, diccionarios y clases.)

## Pruebas manuales (completar al ejecutarlas)
| ID | Resultado obtenido | ¿Coincide? |
| --- | --- | --- |
| P1 | | |
| P2 | | |
| P3 | | |
| P4 | | |
| P5 | | |
| P6 | | |
| P7 | | |

Dificultad observada con un compañero y mejora realizada: (completar).

## Resultado de las pruebas unitarias
(Pegar aquí la salida de `python -m unittest -v`.)
