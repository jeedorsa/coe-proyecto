# Lista de chequeo para la revisión cruzada de repositorios

Sesión 8, primera hora. Cada pareja revisa el repositorio de otra pareja durante 25 minutos y le deja sus comentarios. La calidad de tus comentarios cuenta para la nota (revisión entre pares, 10 %): deben ser **específicos** (dicen dónde), **accionables** (dicen qué hacer) y **basados en evidencia** (lo comprobaste).

El cuaderno de la sesión 8 revisa automáticamente los puntos marcados con ⚙️.

Repositorio revisado: ______________________ · Revisado por: ______________________

| # | Punto | Sí / Parcial / No | Comentario (dónde y qué hacer) |
|---|---|---|---|
| **Valor para el COE** | | | |
| 1 | El README dice la pregunta de negocio, el usuario de la decisión y la decisión propuesta ⚙️ | | |
| 2 | La ficha del caso está completa y la validó el líder del COE ⚙️ | | |
| **Datos: extraer, transformar y cargar** | | | |
| 3 | Clonado en una carpeta nueva, `uv sync` y `uv run python verificar_entorno.py` terminan sin errores | | |
| 4 | `src/` tiene funciones de limpieza y `uv run pytest` pasa ⚙️ | | |
| 5 | La limpieza está justificada: qué se hizo con los nulos y por qué, tipos, duplicados y atípicos (boxplot o regla del RIC); los cruces usan `validate` y una bitácora muestra filas e importe en cada paso | | |
| 6 | No hay datos de la empresa en el repositorio ⚙️ | | |
| **Análisis, gráficos y tablero** | | | |
| 7 | La variable principal está descrita con estadística (centro, dispersión y forma) y hay al menos 5 indicadores, cada uno con su comparación | | |
| 8 | Las conclusiones se basan en los datos: la variación principal está explicada por segmento y se dice lo que los datos no prueban | | |
| 9 | Hay 4 gráficos clave (2 univariados y 2 multivariados), cada uno con un título que dice la conclusión y su interpretación escrita | | |
| 10 | El tablero lee el archivo limpio del flujo, rehace los 4 gráficos clave y pasó la prueba de los 5 segundos, con 3 mejoras anotadas | | |
| **IA aplicada** | | | |
| 11 | El registro de prompts tiene el prompt ganador, la prueba A/B y las respuestas inventadas detectadas ⚙️ | | |
| 12 | Hay un *pull request* con el código del asistente y una nota de lo que propuso mal | | |
| **Código ordenado y documentación** | | | |
| 13 | Los cuadernos corren de principio a fin sin errores (`Restart` y `Run All`) ⚙️ | | |
| 14 | Los *commits* tienen mensajes que explican qué cambió | | |
| 15 | No hay claves, contraseñas ni tokens en el repositorio ⚙️ | | |
| **Demo** | | | |
| 16 | El guion de la demo está completo y dura 10 minutos ⚙️ | | |

**Lo mejor del repositorio (una cosa):**

**Lo primero que cambiaría (una cosa, con el paso concreto):**
