"""
vistas/interfaz.py
==================
Capa de presentación: menús, mensajes y entrada de datos.
"""
import os
import platform
from core.colores import Color


class InterfazConsola:

    @staticmethod
    def limpiar():
        os.system("cls" if platform.system() == "Windows" else "clear")

    @staticmethod
    def menu(titulo: str, opciones: dict) -> str:
        InterfazConsola.limpiar()
        print(Color.titulo(titulo))
        print()
        for k, v in opciones.items():
            print(f"  {Color.AMARILLO}{Color.NEGRITA}{k}{Color.RESET}. {Color.BLANCO}{v}{Color.RESET}")
        print(f"  {Color.ROJO}{Color.NEGRITA}0{Color.RESET}. {Color.BLANCO}Volver / Salir{Color.RESET}")
        print()
        return input(f"{Color.CIAN}  Seleccione una opción: {Color.RESET}").strip()

    @staticmethod
    def pedir(etiqueta: str) -> str:
        return input(f"  {Color.MAGENTA}► {etiqueta}: {Color.RESET}").strip()

    @staticmethod
    def msg_ok(texto: str):
        print(f"\n  {Color.ok(texto)}")

    @staticmethod
    def msg_error(texto: str):
        print(f"\n  {Color.error(texto)}")

    @staticmethod
    def msg_advertencia(texto: str):
        print(f"\n  {Color.advertencia(texto)}")

    @staticmethod
    def pausa():
        input(f"\n  {Color.AZUL}Presione ENTER para continuar...{Color.RESET}")

    # ── Tabla genérica con colores ──────────────────────────────
    @staticmethod
    def tabla(columnas: list, filas: list, colores_fila=None):
        """
        columnas : ['ID', 'Nombre', 'Email', ...]
        filas    : lista de listas con los valores
        colores_fila: función opcional (fila) -> Color.*  para colorear filas
        """
        if not filas:
            print(f"\n  {Color.advertencia('No hay registros para mostrar.')}")
            return

        # Calcular anchos
        anchos = [len(str(c)) for c in columnas]
        for fila in filas:
            for i, celda in enumerate(fila):
                anchos[i] = max(anchos[i], len(str(celda)))

        sep   = "─" * (sum(anchos) + len(anchos) * 3 + 1)
        fmt   = "│ " + " │ ".join(f"{{:<{a}}}" for a in anchos) + " │"

        print(f"\n  {Color.AZUL}{Color.NEGRITA}┌{sep}┐{Color.RESET}")
        print(f"  {Color.AZUL}{Color.NEGRITA}{fmt.format(*columnas)}{Color.RESET}")
        print(f"  {Color.AZUL}{Color.NEGRITA}├{sep}┤{Color.RESET}")

        for fila in filas:
            color = colores_fila(fila) if colores_fila else Color.BLANCO
            print(f"  {color}{fmt.format(*[str(c) for c in fila])}{Color.RESET}")

        print(f"  {Color.AZUL}{Color.NEGRITA}└{sep}┘{Color.RESET}")
