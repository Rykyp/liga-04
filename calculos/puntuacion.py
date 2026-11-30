"""Módulo de cálculos individuales por partida y objetivos."""

import math
from typing import Final

VICTORIA: Final[str] = "V"
EMPATE: Final[str] = "E"
DERROTA: Final[str] = "D"
PUNTOS_VICTORIA: Final[int] = 3
PUNTOS_EMPATE: Final[int] = 1
PUNTOS_DERROTA: Final[int] = 0


def resultado_partida(favor: int, contra: int) -> str:
    """Devuelve 'V', 'E' o 'D' según los goles. Lanza ValueError si hay goles negativos."""
    if favor < 0 or contra < 0:
        raise ValueError("Los goles no pueden ser negativos.")
    if favor > contra:
        return VICTORIA
    elif favor == contra:
        return EMPATE
    return DERROTA


def puntos_partida(resultado: str) -> int:
    """Devuelve los puntos asociados a un resultado ('V', 'E' o 'D'). Lanza ValueError si no es válido."""
    if resultado == VICTORIA:
        return PUNTOS_VICTORIA
    elif resultado == EMPATE:
        return PUNTOS_EMPATE
    elif resultado == DERROTA:
        return PUNTOS_DERROTA
    raise ValueError(f"Resultado no válido: {resultado}")


def porcentaje(parte: int, total: int) -> float:
    """Calcula el porcentaje redondeado a 1 decimal. Lanza ValueError si total <= 0."""
    if total <= 0:
        raise ValueError("El total debe ser mayor que 0.")
    return round((parte / total) * 100, 1)


def victorias_necesarias(puntos: int, objetivo: int) -> int:
    """Calcula las victorias necesarias para alcanzar el objetivo (0 si ya se alcanzó)."""
    faltan: int = objetivo - puntos
    if faltan <= 0:
        return 0
    return math.ceil(faltan / PUNTOS_VICTORIA)


if __name__ == "__main__":
    assert resultado_partida(3, 1) == "V"
    try:
        resultado_partida(-1, 0)
        assert False
    except ValueError:
        pass
    assert puntos_partida("E") == 1
    try:
        puntos_partida("X")
        assert False
    except ValueError:
        pass
    assert porcentaje(1, 3) == 33.3
    try:
        porcentaje(5, 0)
        assert False
    except ValueError:
        pass
    assert victorias_necesarias(21, 31) == 4
    assert victorias_necesarias(30, 30) == 0
    print("Pruebas de control de puntuacion.py superadas.")