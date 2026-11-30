"""Programa principal del gestor de temporada de la liga de videojuegos."""

from typing import Final
from calculos.puntuacion import (
    DERROTA,
    EMPATE,
    VICTORIA,
    porcentaje,
    puntos_partida,
    victorias_necesarias,
)
from calculos.temporada import (
    con_victorias,
    contar,
    puntos_iterativa,
    puntos_recursiva,
    racha_victorias,
    resultados_temporada,
)
from entrada import pedir_entero

# DATOS DEL EQUIPO (LIGA-04)
CODIGO_EQUIPO: Final[str] = "LIGA-04"
NOMBRE_EQUIPO: Final[str] = "Cometas de San Juan"
GOLES_FAVOR: Final[list[int]] = [2, 2, 0, 3, 4, 0, 1, 2, 0, 2, 5, 0]
GOLES_CONTRA: Final[list[int]] = [2, 1, 1, 1, 4, 2, 1, 0, 4, 2, 2, 4]
OBJETIVO_PUNTOS: Final[int] = 24

# CONSTANTES DEL PROGRAMA
VERSION: Final[str] = "1.0.0"
AUTOR_A: Final[str] = "Pablo Mo-Ga"
AUTOR_B: Final[str] = "Rykyp"
OPCION_MIN: Final[int] = 1
OPCION_MAX: Final[int] = 6
TEMP_MIN: Final[int] = 1
TEMP_MAX: Final[int] = 500
SIM_MIN: Final[int] = 1
SIM_MAX: Final[int] = 20


def registrar(historial: list[str], entrada: str) -> None:
    """Añade una entrada al final de la lista historial."""
    historial.append(entrada)


def mostrar_menu() -> None:
    """Imprime las opciones disponibles del menú."""
    print(f"\n{CODIGO_EQUIPO} {NOMBRE_EQUIPO}")
    print("1. Resumen de la temporada")
    print("2. Jornada a jornada")
    print("3. Comparar el cálculo iterativo y el recursivo")
    print("4. Simular las próximas jornadas")
    print("5. Historial de la sesión")
    print("6. Salir")


def opcion_1(resultados: list[str], historial: list[str]) -> None:
    """Muestra el resumen estadístico de la temporada."""
    jornadas: int = len(resultados)
    victorias: int = contar(resultados, VICTORIA)
    empates: int = contar(resultados, EMPATE)
    derrotas: int = contar(resultados, DERROTA)
    puntos: int = puntos_iterativa(resultados)

    print(f"Jornadas jugadas: {jornadas}")
    print(f"Victorias: {victorias} ({porcentaje(victorias, jornadas)}%)")
    print(f"Empates: {empates} ({porcentaje(empates, jornadas)}%)")
    print(f"Derrotas: {derrotas} ({porcentaje(derrotas, jornadas)}%)")
    print(f"Puntos de liga: {puntos}")
    registrar(historial, f"Resumen: {puntos} puntos")


def opcion_2(resultados: list[str], historial: list[str]) -> None:
    """Muestra el desglose jornada a jornada y la mejor racha."""
    acumulado: int = 0
    print("Jornada | Marcador | Resultado | Puntos")
    for i in range(len(resultados)):
        res: str = resultados[i]
        acumulado += puntos_partida(res)
        print(f"{i + 1:<7} | {GOLES_FAVOR[i]}-{GOLES_CONTRA[i]:<6} | {res:<9} | {acumulado}")

    racha: int = racha_victorias(resultados)
    print(f"Racha más larga de victorias seguidas: {racha}")
    registrar(historial, f"Jornada a jornada: racha de {racha}")


def opcion_3(resultados: list[str], historial: list[str]) -> None:
    """Compara el cálculo iterativo y el recursivo repitiendo la temporada."""
    num_temp: int = pedir_entero(f"Temporadas ({TEMP_MIN}-{TEMP_MAX}): ", TEMP_MIN, TEMP_MAX)
    repetida: list[str] = []
    for _ in range(num_temp):
        for res in resultados:
            repetida.append(res)

    print(f"Partidas en total: {len(repetida)}")
    print(f"Iterativa: {puntos_iterativa(repetida)} puntos")
    try:
        rec: int = puntos_recursiva(repetida)
        print(f"Recursiva: {rec} puntos")
    except RecursionError:
        print("Recursiva: no llega, demasiadas llamadas (RecursionError)")

    registrar(historial, f"Comparación con {num_temp} temporadas")


def opcion_4(resultados: list[str], historial: list[str]) -> None:
    """Simula futuras victorias y comprueba si se alcanza el objetivo."""
    puntos_act: int = puntos_iterativa(resultados)
    faltan: int = victorias_necesarias(puntos_act, OBJETIVO_PUNTOS)
    print(f"Puntos actuales: {puntos_act} objetivo: {OBJETIVO_PUNTOS}")
    print(f"Victorias necesarias para el objetivo: {faltan}")

    simular: int = pedir_entero(f"Jornadas que se simulan ({SIM_MIN}-{SIM_MAX}): ", SIM_MIN, SIM_MAX)
    simulada: list[str] = con_victorias(resultados, simular)
    puntos_sim: int = puntos_iterativa(simulada)

    print(f"Ganando las {simular} próximas: {puntos_sim} puntos en {len(simulada)} jornadas")
    if puntos_sim >= OBJETIVO_PUNTOS:
        print("Así se alcanza el objetivo")
    else:
        print("No se alcanza el objetivo")
    print(f"La temporada real sigue con {len(resultados)} jornadas")

    registrar(historial, f"Simulación de {simular} victorias: {puntos_sim}")


def opcion_5(historial: list[str]) -> None:
    """Muestra las acciones registradas durante la sesión actual."""
    if not historial:
        print("Todavía no hay acciones en el historial.")
        return
    for i, linea in enumerate(historial, start=1):
        print(f"{i}. {linea}")


def main() -> None:
    """Punto de entrada principal de la aplicación."""
    print(f"Gestor de temporada {VERSION} {AUTOR_A} {AUTOR_B}")
    resultados: list[str] = resultados_temporada(GOLES_FAVOR, GOLES_CONTRA)
    historial: list[str] = []

    try:
        while True:
            mostrar_menu()
            opcion: int = pedir_entero("Opción: ", OPCION_MIN, OPCION_MAX)
            match opcion:
                case 1:
                    opcion_1(resultados, historial)
                case 2:
                    opcion_2(resultados, historial)
                case 3:
                    opcion_3(resultados, historial)
                case 4:
                    opcion_4(resultados, historial)
                case 5:
                    opcion_5(historial)
                case 6:
                    break
    except KeyboardInterrupt:
        print("\nPrograma interrumpido por el usuario.")


if __name__ == "__main__":
    main()