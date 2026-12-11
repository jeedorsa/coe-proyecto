"""Funciones de limpieza del proyecto. Una función por problema; cada una recibe y devuelve una serie o tabla nueva.

Ejemplo de uso en un cuaderno de cuadernos/:
    import sys; sys.path.append("../src")
    from limpieza import normalizar_texto
"""
import pandas as pd


def normalizar_texto(serie: pd.Series) -> pd.Series:
    """Quita espacios sobrantes y deja cada palabra con mayúscula inicial: ' LIMA  norte ' → 'Lima Norte'."""
    return serie.str.strip().str.replace(r"\s+", " ", regex=True).str.title()


# Agrega aquí las funciones de tu caso (sesión 2): a_numero, a_fecha, quitar_duplicados, cruces con validate...
