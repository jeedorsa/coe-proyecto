"""Comprueba que el entorno del curso está listo.

Uso, desde la carpeta del repositorio:
    uv run python verificar_entorno.py

Revisa la versión de Python, que se use el entorno del proyecto (.venv), los paquetes del curso,
Git, el kernel de Jupyter, la lectura y escritura de Parquet, DuckDB y las carpetas del repositorio.
Si algo falla, copia el mensaje completo en el foro del aula virtual.
"""
import importlib
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

PAQUETES = ["pandas", "numpy", "pyarrow", "duckdb", "matplotlib", "seaborn", "plotly", "sklearn",
            "pydantic", "pandera", "openpyxl", "ipykernel", "nbformat", "nbclient", "pytest"]
CARPETAS = ["datos/crudos", "datos/procesados", "cuadernos", "src", "tests", "tablero", "docs", "practica"]
RAIZ = Path(__file__).resolve().parent
faltas = []


def informar(ok, texto, ayuda=""):
    print(f"  [{'OK' if ok else 'FALTA'}] {texto}")
    if not ok:
        faltas.append(f"{texto}. {ayuda}".strip())


print("\n1. Python")
v = sys.version_info
informar(v[:2] == (3, 12), f"Python {v.major}.{v.minor}.{v.micro}", "Instala Python 3.12 con «uv python install 3.12» y vuelve a correr «uv sync».")
en_venv = Path(sys.prefix).resolve() == (RAIZ / ".venv").resolve() or os.environ.get("VIRTUAL_ENV", "").endswith(".venv")
informar(en_venv, f"Entorno del proyecto: {sys.prefix}", "Corre el script con «uv run python verificar_entorno.py» desde la carpeta del repositorio.")

print("\n2. Paquetes del curso")
for nombre in PAQUETES:
    try:
        modulo = importlib.import_module(nombre)
        informar(True, f"{nombre} {getattr(modulo, '__version__', '')}")
    except Exception as error:  # noqa: BLE001
        informar(False, f"{nombre} no se puede importar ({type(error).__name__})", "Corre «uv sync». Si falla la descarga, pide a TI acceso a PyPI.")

print("\n3. Herramientas")
git = shutil.which("git")
if git:
    salida = subprocess.run([git, "--version"], capture_output=True, text=True).stdout.strip()
    informar(True, salida)
else:
    informar(False, "Git no está instalado o no está en el PATH", "Instala Git (paso 1 de la guía de instalación) y abre una terminal nueva.")
try:
    import ipykernel  # noqa: F401  (VS Code usa este kernel)
    informar(True, "Kernel de Jupyter disponible para VS Code")
except Exception:  # noqa: BLE001
    informar(False, "Kernel de Jupyter", "Corre «uv sync» y en VS Code elige el kernel .venv.")

print("\n4. Prueba rápida de datos")
try:
    import duckdb
    import pandas as pd

    with tempfile.TemporaryDirectory() as tmp:
        ruta = Path(tmp) / "prueba.parquet"
        pd.DataFrame({"zona": ["Norte", "Sur", "Sur"], "importe": [10.0, 20.0, 30.0]}).to_parquet(ruta, index=False)
        total = duckdb.sql(f"SELECT SUM(importe) FROM '{ruta.as_posix()}' WHERE zona = 'Sur'").fetchall()[0][0]
    informar(total == 50.0, "pandas escribe Parquet y DuckDB lo consulta", "Corre «uv sync» de nuevo; si persiste, avisa en el foro.")
except Exception as error:  # noqa: BLE001
    informar(False, f"Prueba de Parquet y DuckDB ({type(error).__name__}: {error})", "Corre «uv sync» de nuevo; si persiste, avisa en el foro.")

print("\n5. Carpetas del repositorio")
faltan_carpetas = [c for c in CARPETAS if not (RAIZ / c).is_dir()]
informar(not faltan_carpetas, "Estructura de carpetas" + (f" (faltan: {', '.join(faltan_carpetas)})" if faltan_carpetas else ""),
         "Vuelve a clonar el repositorio plantilla.")

print()
if faltas:
    print("Falta 1 cosa:" if len(faltas) == 1 else f"Faltan {len(faltas)} cosas:")
    for f in faltas:
        print(f"  - {f}")
    print("\nCopia este mensaje en el foro del aula virtual si no logras resolverlo.")
    sys.exit(1)
print("Entorno listo")
