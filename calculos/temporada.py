"""Módulo de cálculos agregados sobre una temporada completa."""

from calculos.puntuacion import VICTORIA, puntos_partida, resultado_partida


def contar(resultados: list[str], buscado: str) -> int:
    """Cuenta cuántas veces aparece buscado en la lista de resultados."""
    total: int = 0
    for res in resultados:
        if res == buscado:
            total += 1
    return total


def resultados_temporada(favor: list[int], contra: list[int]) -> list[str]:
    """Devuelve la lista de resultados de cada jornada. Lanza ValueError si difieren en longitud."""
    if len(favor) != len(contra):
        raise ValueError("Las listas de goles deben tener la misma longitud.")
    resultados: list[str] = []
    for i in range(len(favor)):
        resultados.append(resultado_partida(favor[i], contra[i]))
    return resultados


def puntos_iterativa(resultados: list[str]) -> int:
    """Calcula los puntos totales de la temporada mediante un bucle."""
    total: int = 0
    for res in resultados:
        total += puntos_partida(res)
    return total


def puntos_recursiva(resultados: list[str], desde: int = 0) -> int:
    """Calcula los puntos totales de la temporada de forma recursiva."""
    if desde == len(resultados):
        return 0
    return puntos_partida(resultados[desde]) + puntos_recursiva(resultados, desde + 1)


def racha_victorias(resultados: list[str]) -> int:
    """Devuelve la racha máxima de victorias consecutivas."""
    actual: int = 0
    mejor: int = 0
    for res in resultados:
        if res == VICTORIA:
            actual += 1
            if actual > mejor:
                mejor = actual
        else:
            actual = 0
    return mejor


def con_victorias(resultados: list[str], jornadas: int) -> list[str]:
    """Devuelve una lista nueva con jornadas victorias añadidas sin modificar la original."""
    for _ in range(jornadas):
        resultados = resultados + [VICTORIA]
    return resultados


if __name__ == "__main__":
    assert contar(["V", "D", "V"], "V") == 2
    assert resultados_temporada([3, 1, 2], [1, 1, 4]) == ["V", "E", "D"]
    assert puntos_recursiva(["V", "E", "D", "V"]) == 7
    assert racha_victorias(["V", "V", "D", "V", "V", "V"]) == 3
    assert con_victorias(["D"], 2) == ["D", "V", "V"]
    print("Pruebas de control de temporada.py superadas.")