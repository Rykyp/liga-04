"""Pruebas unitarias para el módulo calculos.temporada."""

import pytest
from calculos.temporada import (
    con_victorias,
    contar,
    puntos_iterativa,
    puntos_recursiva,
    racha_victorias,
    resultados_temporada,
)


def test_contar() -> None:
    assert contar(["V", "D", "V"], "V") == 2


def test_resultados_temporada() -> None:
    assert resultados_temporada([3, 1, 2], [1, 1, 4]) == ["V", "E", "D"]


def test_resultados_temporada_error() -> None:
    with pytest.raises(ValueError):
        resultados_temporada([3, 1], [1])


def test_puntos_iterativa_y_recursiva() -> None:
    lista: list[str] = ["V", "E", "D", "V"]
    assert puntos_iterativa(lista) == 7
    assert puntos_recursiva(lista) == 7
    assert puntos_iterativa(lista) == puntos_recursiva(lista)


def test_puntos_recursiva_overflow() -> None:
    lista_larga: list[str] = []
    for _ in range(5000):
        lista_larga.append("V")
    with pytest.raises(RecursionError):
        puntos_recursiva(lista_larga)


def test_racha_victorias() -> None:
    assert racha_victorias(["V", "V", "D", "V", "V", "V"]) == 3


def test_con_victorias_no_muta() -> None:
    original: list[str] = ["D"]
    simulada: list[str] = con_victorias(original, 2)
    assert simulada == ["D", "V", "V"]
    assert original == ["D"]