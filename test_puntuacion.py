"""Pruebas unitarias para el módulo calculos.puntuacion."""

import pytest
from calculos.puntuacion import (
    porcentaje,
    puntos_partida,
    resultado_partida,
    victorias_necesarias,
)


def test_resultado_partida() -> None:
    assert resultado_partida(3, 1) == "V"
    assert resultado_partida(2, 2) == "E"
    assert resultado_partida(0, 1) == "D"


def test_resultado_partida_negativo() -> None:
    with pytest.raises(ValueError):
        resultado_partida(-1, 0)


def test_puntos_partida() -> None:
    assert puntos_partida("V") == 3
    assert puntos_partida("E") == 1
    assert puntos_partida("D") == 0


def test_puntos_partida_invalido() -> None:
    with pytest.raises(ValueError):
        puntos_partida("X")


def test_porcentaje() -> None:
    assert porcentaje(1, 3) == 33.3


def test_porcentaje_total_cero() -> None:
    with pytest.raises(ValueError):
        porcentaje(5, 0)


def test_victorias_necesarias() -> None:
    assert victorias_necesarias(21, 31) == 4
    assert victorias_necesarias(30, 30) == 0