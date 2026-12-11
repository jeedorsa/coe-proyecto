"""Pruebas de src/limpieza.py. Se corren con «uv run pytest» desde la carpeta del repositorio."""
import pandas as pd

from limpieza import normalizar_texto


def test_normalizar_texto_quita_espacios_y_ordena_mayusculas():
    assert normalizar_texto(pd.Series([" LIMA  norte ", "callao"])).tolist() == ["Lima Norte", "Callao"]


# Agrega una prueba por cada función de tu caso, con los casos raros que encontraste al perfilar.
