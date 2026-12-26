# Sesión 8 · Demo final del curso fundamental

**Hoy** cada pareja muestra su proyecto con los datos de su caso del COE: el flujo en Python, el análisis, el tablero en Power BI y cómo usó la IA.

| Hora (Perú) | Bloque |
|---|---|
| 4:30-4:35 | Orden de las demos |
| 4:35-5:00 | **Revisión cruzada:** cada pareja revisa el repositorio de otra con la lista de abajo (25 minutos) |
| 5:00-5:15 | **Últimas mejoras** con los comentarios que recibieron |
| 5:15-5:25 | Pausa y preparar la pantalla para la demo |
| 5:25-6:20 | **Demos:** 10 minutos por pareja y 2 minutos de preguntas |
| 6:20-6:30 | Cierre y encuesta |

---

## 1 · Revisión cruzada (25 minutos)

Revisas el repositorio de otra pareja y le dejas comentarios. La calidad de tus comentarios cuenta para la nota (revisión entre pares, 10 %). Un buen comentario:

- **dice dónde** («en la celda 12 del cuaderno»),
- **dice qué hacer** («agrega el porcentaje de nulos antes de borrar»),
- **está comprobado** (lo corriste o lo viste, no lo supones).

Cópiala en un archivo nuevo `docs/revision_<pareja>.md` del repositorio revisado, o mándasela a la pareja por el chat.

Repositorio revisado: ______________________ · Revisado por: ______________________

| # | Punto | Sí / Parcial / No | Comentario (dónde y qué hacer) |
|---|---|---|---|
| **Valor para el COE** | | | |
| 1 | El README dice la pregunta de negocio, quién toma la decisión y qué proponen | | |
| 2 | La ficha del caso (`docs/ficha_del_caso.md`) está completa | | |
| **Datos: extraer, transformar y cargar** (clases 2 y 3) | | | |
| 3 | El cuaderno corre de principio a fin sin errores: **Reiniciar** y **Ejecutar todo** (*Restart* y *Run All*) | | |
| 4 | La limpieza está explicada: texto, tipos de dato, duplicados y fechas, con el antes y el después | | |
| 5 | Los nulos tienen su porcentaje y una decisión justificada (recuperar de la misma columna, de otras columnas, un estadístico o borrar) | | |
| 6 | Los atípicos se revisaron con el boxplot o la regla del rango intercuartil, y se dice qué se hizo con ellos (revisar no es borrar) | | |
| 7 | Cada cruce (`merge`) muestra las filas antes y después: no duplicó filas ni infló montos | | |
| 8 | La tabla limpia se guarda en `datos/procesados/` y el resto del trabajo parte de ahí | | |
| **Análisis y gráficos** (clases 4 y 5) | | | |
| 9 | La variable principal tiene su estadística descriptiva (media, mediana, cuartiles) y se dice cuál representa el caso típico | | |
| 10 | Los indicadores se comparan con algo: una meta, el año anterior u otro segmento | | |
| 11 | La variación principal se explica por segmento (zona, producto, canal…) y se dice lo que los datos **no** prueban | | |
| 12 | Los gráficos tienen un título que dice la conclusión, ejes con nombre y el tipo correcto para la pregunta | | |
| **Tablero en Power BI** (clase 6) | | | |
| 13 | La tabla del tablero sale del cuaderno, y las medidas (DAX) dan los mismos números que los valores de control | | |
| 14 | El tablero responde una pregunta y pasó la prueba de los 5 segundos | | |
| **IA aplicada** (clases 5 y 7) | | | |
| 15 | El registro de IA (`docs/registro_de_prompts.md`) tiene la prueba A/B, la tarjeta de auditoría y las 8 preguntas | | |
| 16 | Cada uso de la IA dice cómo se verificó (contra qué valor de control) | | |
| **Orden y seguridad** | | | |
| 17 | No hay datos de la empresa, claves ni contraseñas en el repositorio | | |
| 18 | Los mensajes de los *commits* dicen qué cambió | | |
| **Demo** | | | |
| 19 | El guion (`docs/guion_demo.md`) está completo y dura 10 minutos | | |

**Lo mejor del repositorio (una cosa):**

**Lo primero que cambiaría (una cosa, con el paso concreto):**

> **Extra, no visto en clase:** funciones de limpieza en `src/` con pruebas (`uv run pytest`) y un *pull request* con código del asistente. Suman, pero no se exigen.

---

## 2 · La demo (10 minutos + 2 de preguntas)

| Minuto | Parte | Qué muestran |
|---|---|---|
| 0-1 | **Problema** | La decisión que quieren mejorar y quién la toma |
| 1-2 | **Hallazgo** | La respuesta principal, con una cifra y contra qué se compara |
| 2-3 | **Decisión** | Qué proponen hacer distinto y el impacto estimado |
| 3-8 | **Demostración en vivo** | El cuaderno corre, el tablero responde una pregunta en vivo y cómo usaron la IA (y qué verificaron) |
| 8-10 | **Límites y siguiente paso** | Qué no saben todavía, qué datos faltan y qué harían después |

**Plan B si algo falla en vivo:** capturas del tablero y del cuaderno en la carpeta `tablero/`.

**Cómo se califica la demo** (15 % de la nota; la califican el docente, los líderes del COE y los pares):

| Criterio | Peso | Excelente |
|---|---|---|
| Mensaje | 25 % | Problema, hallazgo y decisión quedan claros en los primeros 2 minutos |
| Demostración en vivo | 25 % | La solución funciona en vivo con los datos del caso |
| Dominio técnico | 25 % | Explican y defienden sus decisiones (datos, análisis, IA) y sus límites |
| Preguntas y tiempo | 25 % | Responden con evidencia y cumplen los 10 minutos |

---

## 3 · Tu evaluación de las otras parejas (pares, 25 % de la nota de la demo)

Mientras miras cada demo, pon de 1 a 4 en cada criterio (4 = excelente, 3 = bien, 2 = a medias, 1 = no se ve). Entrégasela al docente al final.

| Pareja | Mensaje | Demostración en vivo | Dominio técnico | Preguntas y tiempo | Lo mejor que vi |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |
| | | | | | |
