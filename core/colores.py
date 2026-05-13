"""
core/colores.py
===============
Códigos ANSI para colorear la salida en consola.
Uso: print(Color.VERDE + "texto" + Color.RESET)
"""


class Color:
    RESET   = "\033[0m"
    NEGRITA = "\033[1m"

    # Texto
    ROJO    = "\033[91m"
    VERDE   = "\033[92m"
    AMARILLO= "\033[93m"
    AZUL    = "\033[94m"
    MAGENTA = "\033[95m"
    CIAN    = "\033[96m"
    BLANCO  = "\033[97m"

    # Fondo
    F_AZUL    = "\033[44m"
    F_VERDE   = "\033[42m"
    F_ROJO    = "\033[41m"
    F_AMARILLO= "\033[43m"

    @staticmethod
    def ok(texto: str) -> str:
        return f"{Color.VERDE}{Color.NEGRITA}✔  {texto}{Color.RESET}"

    @staticmethod
    def error(texto: str) -> str:
        return f"{Color.ROJO}{Color.NEGRITA}✘  {texto}{Color.RESET}"

    @staticmethod
    def advertencia(texto: str) -> str:
        return f"{Color.AMARILLO}{Color.NEGRITA}⚠  {texto}{Color.RESET}"

    @staticmethod
    def info(texto: str) -> str:
        return f"{Color.CIAN}{texto}{Color.RESET}"

    @staticmethod
    def titulo(texto: str) -> str:
        borde = "═" * (len(texto) + 4)
        return (
            f"\n{Color.AZUL}{Color.NEGRITA}╔{borde}╗\n"
            f"║  {texto}  ║\n"
            f"╚{borde}╝{Color.RESET}"
        )
