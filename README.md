# Proyecto COE · <nombre del caso>

> **¿Primera vez?** Sigue [INSTALACION.md](INSTALACION.md) para instalar el entorno (Windows, unos 20 minutos).

Repositorio de la pareja <nombre 1> y <nombre 2> en el curso fundamental Fundamentos de Data Analytics del COE (diciembre de 2026 y enero de 2027).

**Pregunta de negocio:** <una línea; el detalle está en [docs/ficha_del_caso.md](docs/ficha_del_caso.md)>
**Usuario de la decisión:** <cargo o área>
**Líder del COE que valida el caso:** <nombre>

## Cómo ejecutar este proyecto

Requisitos: Git, uv y VS Code con las extensiones Python y Jupyter. Instalación paso a paso en Windows: [INSTALACION.md](INSTALACION.md).

```bash
git clone <enlace del repositorio>
cd <carpeta del repositorio>
uv sync                                   # crea .venv con los paquetes del curso
uv run python verificar_entorno.py        # debe terminar con «Entorno listo»
uv run pytest                             # corre las pruebas de src/
```

Luego abre la carpeta en VS Code, abre `00_prueba.ipynb`, elige el kernel `.venv` y ejecuta todas las celdas.

Los datos del caso **no están en el repositorio**. Pide la muestra al líder del COE y cópiala en `datos/crudos/`.

## Estructura

| Carpeta | Qué va ahí |
|---|---|
| `datos/crudos/` | Los archivos tal como llegan. Nunca se editan a mano y no se suben (están en `.gitignore`) |
| `datos/procesados/` | Lo que genera el código (por ejemplo, la tabla analítica en Parquet). Se puede borrar y volver a crear |
| `cuadernos/` | Cuadernos de análisis del proyecto, numerados en orden: `01_perfilado.ipynb`, `02_limpieza.ipynb`… |
| `src/` | Funciones que se reutilizan (limpieza, cálculos) |
| `tests/` | Pruebas de las funciones de `src/`, con `pytest` |
| `tablero/` | Plantilla del tablero de Power BI (`.pbit`, sin datos) y capturas |
| `docs/` | Ficha del caso, registro de prompts, guion de la demo y lista de chequeo |
| `practica/` | Cuadernos de práctica del curso (Distribuidora Huarango), que se descargan cada semana del aula virtual |

## Orden de ejecución

1. `cuadernos/01_perfilado.ipynb`: <qué hace>
2. `cuadernos/02_limpieza.ipynb`: <qué hace; deja `datos/procesados/<tabla>.parquet`>
3. `cuadernos/03_descriptivo.ipynb`: <qué hace>
4. `tablero/<archivo>.pbit`: <qué muestra; lee `datos/procesados/<tabla>.parquet`>

## Decisiones de limpieza

| Problema encontrado | Decisión | Filas afectadas | Quién la validó |
|---|---|---|---|
| | | | |

## Uso de IA

Ver [docs/registro_de_prompts.md](docs/registro_de_prompts.md): prompts usados, qué se verificó y qué respuestas inventadas se detectaron. Solo se usaron los servicios de IA aprobados por la empresa y datos permitidos por sus reglas.
