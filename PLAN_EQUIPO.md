# Plan de trabajo: Natalia, Valentina, Karol y Kevin

Cada integrante es dueña/dueño de **una pantalla**: su parte de **frontend** (carpeta `frontend/`) y su parte de **backend** (carpeta `backend/`). Todo el código parte de plantillas con la descripción de lo que hay que construir; lo escribe cada quien desde cero.

| Integrante | Pantalla | Backend (lógica y datos) | Frontend (interfaz) | Pruebas que debe poner en verde |
| --- | --- | --- | --- | --- |
| Natalia | Inicio | `backend/alias.py` | `frontend/inicio.py` (+ mantiene `frontend/ventana.py` y `main.py`) | `tests/test_alias.py` |
| Valentina | Juego | `backend/modelo.py` (`Pregunta`, `Partida`) | `frontend/juego.py` | `tests/test_partida.py` (incluye U1 a U3) |
| Karol | Resultado | `backend/historial.py` | `frontend/resultado.py` | `tests/test_historial.py` |
| Kevin | Clasificación | `backend/clasificacion.py`, `backend/preguntas.py`, `datos/preguntas.json` (10 preguntas) | `frontend/clasificacion.py` | `tests/test_clasificacion.py`, `tests/test_preguntas.py` |

## Reglas de convivencia
- El frontend solo habla con el backend por los nombres definidos en las plantillas (están en los comentarios de cada archivo). No cambien un nombre sin avisar al grupo.
- El backend no importa `tkinter` ni dibuja nada; el frontend no calcula puntajes ni toca archivos.
- Cada una trabaja solo en sus archivos, así casi no hay conflictos al fusionar.
- Orden recomendado: primero el backend de cada una (las pruebas le dicen cuándo está listo), después su pantalla. Valentina y Natalia desbloquean al resto: `Partida` y `validar_alias`.

## Flujo en GitHub
1. Una persona crea el repositorio y agrega a las otras tres como colaboradoras; sube la plantilla en el primer commit.
2. Cada quien configura su identidad: `git config user.name "Tu nombre"` y `git config user.email "tu_correo_de_github"`.
3. Una rama por persona: `natalia-inicio`, `valentina-juego`, `karol-resultado`, `kevin-clasificacion`.
4. Commits pequeños y con mensaje claro. Antes de empezar cada sesión: `git pull`.
5. Se integra con Pull Request hacia `main`, revisado por otra persona.

## Cómo ejecutar
```
python -m unittest -v     # pruebas (al inicio fallan todas; cada una debe dejar verdes las suyas)
python main.py            # la aplicación
```

## Commits sugeridos por persona (cada uno es un avance real)
**Natalia (días 1 a 6 y 12)**
1. Implementa validar_alias con sus pruebas en verde
2. Crea la pantalla de inicio con campo de alias y botones
3. Muestra el error de alias y conecta con la creación de la partida
4. Mejora de usabilidad tras la prueba con un compañero (foco, Enter, ventana estrecha)

**Valentina (días 3 a 6)**
1. Implementa Pregunta con validaciones
2. Implementa Partida: responder una sola vez, aciertos, errores y puntaje
3. Crea la pantalla de juego con opciones y botón Confirmar
4. Agrega retroalimentación, bloqueo de opciones y atajos de teclado

**Karol (días 8 a 9)**
1. Implementa Historial.cargar con manejo de archivo ausente o dañado
2. Implementa guardar_partida con consecutivo y escritura sin perder datos
3. Crea la pantalla de resultado con aciertos, errores y puntaje
4. Guarda la partida una sola vez y muestra los errores de guardado

**Kevin (días 1 a 2, 8 a 9 y 13)**
1. Completa el banco de diez preguntas
2. Implementa cargar_preguntas
3. Implementa mejores_partidas con desempate
4. Crea la pantalla y la tabla de clasificación; completa el README (P1 a P7)

## Sustentación
Todas deben poder explicar su pantalla de principio a fin y el recorrido completo: clic en "Iniciar partida" -> validación del alias -> preguntas -> puntaje -> guardado -> clasificación.
