import numpy as np
import pytest

from gfs_utils import altura_capas, convertir, punto_mas_cercano


def test_kelvin_a_celsius():
    assert convertir(273.15, 1, -273.15) == pytest.approx(0.0)


def test_humedad_a_gkg():
    assert convertir(0.01, 1000, 0) == pytest.approx(10.0)


def test_punto_mas_cercano_en_malla_simple():
    geolat, geolon = np.meshgrid(np.array([10.0, 20.0, 30.0]),
                                 np.array([250.0, 260.0, 270.0]),
                                 indexing="ij")
    assert punto_mas_cercano(geolat, geolon, 21, 259) == (1, 1)


def test_punto_mas_cercano_acepta_longitud_negativa():
    geolat, geolon = np.meshgrid(np.array([10.0, 20.0]),
                                 np.array([250.0, 260.0]),
                                 indexing="ij")
    # -100 grados equivale a 260 grados este
    assert punto_mas_cercano(geolat, geolon, 20, -100) == (1, 1)


def test_altura_capas_es_promedio_en_km():
    zh = np.array([3000.0, 1000.0, 0.0])
    assert altura_capas(zh) == pytest.approx([2.0, 0.5])
