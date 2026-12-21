"""Funciones de cálculo de la app GFS, separadas para poder probarlas."""

import numpy as np


def convertir(datos, factor, suma):
    """Convierte unidades: datos * factor + suma."""
    return datos * factor + suma


def punto_mas_cercano(geolat, geolon, lat, lon):
    """Devuelve (fila, columna) del punto de malla más cercano a (lat, lon).

    geolat y geolon son arreglos 2D; lon se pasa a 0-360.
    """
    lon = lon % 360
    distancia = (geolat - lat) ** 2 + (geolon - lon) ** 2
    fila, columna = np.unravel_index(np.argmin(distancia), distancia.shape)
    return int(fila), int(columna)


def altura_capas(zh_columna):
    """Altura media de cada capa (km) a partir de las alturas de las interfaces (m).

    zh_columna: arreglo 1D con las alturas de las 65 interfaces, de arriba hacia abajo.
    """
    zh = np.asarray(zh_columna)
    return (zh[:-1] + zh[1:]) / 2 / 1000
