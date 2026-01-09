import pytest
from reto_05_filtrar_pares import filtrar_pares


def test_lista_normal():
    assert filtrar_pares([1, 2, 3, 4, 5, 6]) == [2, 4, 6]


def test_mezcla_tipos():
    assert filtrar_pares([1, "2", 4, None, 7, 8]) == [4, 8]


def test_lista_vacia():
    assert filtrar_pares([]) == []


def test_none_devuelve_lista_vacia():
    assert filtrar_pares(None) == []


def test_tipo_incorrecto_lanza_typeerror():
    with pytest.raises(TypeError):
        filtrar_pares("123")
