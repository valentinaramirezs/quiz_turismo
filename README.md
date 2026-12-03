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
Paradigma de Programación:
Se utilizó la Programación Orientada a Objetos (POO) para definir entidades principales como Pregunta y Partida encapsulando sus atributos y comportamientos.
Elección de Estructuras de Datos:
Clases: Modelan las entidades de la lógica (Pregunta y Partida) asegurando el cumplimiento de las reglas del negocio y la separación de la interfaz.
Listas: Se utilizan para almacenar las 10 preguntas y las opciones de respuesta, ya que mantienen un orden secuencial fijo y permiten un recorrido predecible.
Diccionarios: Se usaron en la persistencia JSON y en la clase Partida para registrar las respuestas por índice ({posicion: opcion_elegida}) e impedir que un jugador sume puntos duplicados al hacer clic varias veces en una misma pregunta.

## Pruebas manuales (completar al ejecutarlas)
| ID | Resultado obtenido | ¿Coincide? |
| --- | --- | --- |
| P1 | Muestra mensaje de advertencia indicando alias inválido y bloquea el inicio de la partida. | Sí |
| P2 | Impide avanzar sin elegir opción; al responder correctamente suma exactamente 10 puntos una sola vez. | Sí |
| P3 | Al finalizar con 7 aciertos y 3 errores, calcula 70 puntos y registra exactamente una entrada en el historial. | Sí |
| P4 | Al responder todo incorrectamente, muestra 0 puntos y conserva intacta la partida previa en el historial. | Sí |
| P5 | Al cargar historial con múltiples puntajes, la tabla de clasificación muestra únicamente las 5 mejores ordenadas de mayor a menor y desempata por orden de llegada. | Sí |
| P6 | Al ejecutar en una carpeta sin archivo JSON previo, la app abre sin errores y crea el historial automáticamente en la primera partida. | Sí |
| P7 | Al simular un error de lectura/escritura en los datos, la app despliega un mensaje comprensible y no sobrescribe el historial previo. | Sí |
```[cite: 1, 10]
Dificultad observada con un compañero y mejora realizada: (completar).

## Resultado de las pruebas unitarias
test_conserva_espacios_internos (tests.test_alias.PruebasAlias.test_conserva_espacios_internos) ... ok
test_quita_espacios_de_los_extremos (tests.test_alias.PruebasAlias.test_quita_espacios_de_los_extremos) ... ok
test_rechaza_longitud_fuera_de_rango (tests.test_alias.PruebasAlias.test_rechaza_longitud_fuera_de_rango) ... ok
test_rechaza_vacio_o_solo_espacios (tests.test_alias.PruebasAlias.test_rechaza_vacio_o_solo_espacios) ... ok
test_con_menos_de_cinco_devuelve_todas (tests.test_clasificacion.PruebasClasificacion.test_con_menos_de_cinco_devuelve_todas) ... ok
test_lista_vacia (tests.test_clasificacion.PruebasClasificacion.test_lista_vacia) ... ok
test_no_modifica_la_lista_original (tests.test_clasificacion.PruebasClasificacion.test_no_modifica_la_lista_original) ... ok
test_top5_con_empate_gana_la_registrada_antes (tests.test_clasificacion.PruebasClasificacion.test_top5_con_empate_gana_la_registrada_antes) ... ok
test_un_alias_puede_aparecer_varias_veces (tests.test_clasificacion.PruebasClasificacion.test_un_alias_puede_aparecer_varias_veces) ... ok
test_archivo_ilegible_no_se_sobrescribe (tests.test_historial.PruebasHistorial.test_archivo_ilegible_no_se_sobrescribe) ... ok
test_consecutivo_continua_tras_reiniciar (tests.test_historial.PruebasHistorial.test_consecutivo_continua_tras_reiniciar) ... ok
test_consecutivo_usa_el_mayor_numero_guardado (tests.test_historial.PruebasHistorial.test_consecutivo_usa_el_mayor_numero_guardado) ... ok
test_conserva_los_datos_al_reiniciar (tests.test_historial.PruebasHistorial.test_conserva_los_datos_al_reiniciar) ... ok
test_formato_invalido_lanza_error (tests.test_historial.PruebasHistorial.test_formato_invalido_lanza_error) ... ok
test_guardar_crea_la_carpeta_y_numera_desde_1 (tests.test_historial.PruebasHistorial.test_guardar_crea_la_carpeta_y_numera_desde_1) ... ok
test_sin_archivo_empieza_vacio (tests.test_historial.PruebasHistorial.test_sin_archivo_empieza_vacio) ... ok
test_alias_invalido_no_crea_la_partida (tests.test_partida.PruebasPartida.test_alias_invalido_no_crea_la_partida) ... ok
test_no_se_avanza_sin_responder (tests.test_partida.PruebasPartida.test_no_se_avanza_sin_responder) ... ok
test_numero_actual_y_total (tests.test_partida.PruebasPartida.test_numero_actual_y_total) ... ok
test_opcion_fuera_de_rango (tests.test_partida.PruebasPartida.test_opcion_fuera_de_rango) ... ok
test_siete_aciertos_y_tres_errores_dan_70 (tests.test_partida.PruebasPartida.test_siete_aciertos_y_tres_errores_dan_70) ... ok
test_todo_incorrecto_da_cero_y_todo_correcto_da_cien (tests.test_partida.PruebasPartida.test_todo_incorrecto_da_cero_y_todo_correcto_da_cien) ... ok
test_u1_respuesta_correcta_suma_un_acierto_y_10_puntos (tests.test_partida.PruebasPartida.test_u1_respuesta_correcta_suma_un_acierto_y_10_puntos) ... ok
test_u2_respuesta_incorrecta_no_suma (tests.test_partida.PruebasPartida.test_u2_respuesta_incorrecta_no_suma) ... ok
test_u3_repetir_la_misma_respuesta_cuenta_una_sola_vez (tests.test_partida.PruebasPartida.test_u3_repetir_la_misma_respuesta_cuenta_una_sola_vez) ... ok
test_correcta_debe_estar_entre_0_y_3 (tests.test_partida.PruebasPregunta.test_correcta_debe_estar_entre_0_y_3) ... ok
test_es_correcta (tests.test_partida.PruebasPregunta.test_es_correcta) ... ok
test_exige_cuatro_opciones (tests.test_partida.PruebasPregunta.test_exige_cuatro_opciones) ... ok
test_archivo_inexistente_lanza_error (tests.test_preguntas.PruebasPreguntas.test_archivo_inexistente_lanza_error) ... ok
test_carga_objetos_pregunta_desde_json (tests.test_preguntas.PruebasPreguntas.test_carga_objetos_pregunta_desde_json) ... ok
test_el_banco_real_tiene_diez_preguntas_validas (tests.test_preguntas.PruebasPreguntas.test_el_banco_real_tiene_diez_preguntas_validas) ... ok

----------------------------------------------------------------------
Ran 32 tests in 0.119s

OK

