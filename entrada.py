"""Módulo de entrada segura de datos por consola."""


def pedir_entero(mensaje: str, minimo: int, maximo: int) -> int:
    """Pide un número entero en el rango [minimo, maximo] hasta que sea válido."""
    while True:
        entrada: str = input(mensaje)
        try:
            numero: int = int(entrada)
        except ValueError:
            print(f"«{entrada}» no es un número entero.")
            continue
        if minimo <= numero <= maximo:
            return numero
        print(f"Tiene que estar entre {minimo} y {maximo}.")