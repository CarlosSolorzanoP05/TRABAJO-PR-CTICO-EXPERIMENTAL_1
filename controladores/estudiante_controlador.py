"""
controladores/estudiante_controlador.py
========================================
Implementa CRUDInterface para la entidad Estudiante.
"""
from core.interfaces import CRUDInterface
from core.colores import Color
from modelos.estudiante import Estudiante
from vistas.interfaz import InterfazConsola


class EstudianteControlador(CRUDInterface):

    def __init__(self, vista: InterfazConsola):
        self.vista = vista
        self._lista: list[Estudiante] = []

    # ── helpers privados ──────────────────────────────────────
    def _pedir_notas(self) -> list:
        while True:
            raw = self.vista.pedir("Notas separadas por coma (ej: 8,9,10)")
            try:
                notas = [float(n.strip()) for n in raw.split(",")]
                if all(0 <= n <= 10 for n in notas):
                    return notas
                self.vista.msg_error("Las notas deben estar entre 0 y 10.")
            except ValueError:
                self.vista.msg_error("Formato inválido. Use números separados por coma.")

    def _id_valido(self, prompt="ID del estudiante") -> int | None:
        raw = self.vista.pedir(prompt)
        try:
            idx = int(raw)
            if 0 <= idx < len(self._lista):
                return idx
            self.vista.msg_error(f"ID fuera de rango. Existen {len(self._lista)} estudiante(s).")
        except ValueError:
            self.vista.msg_error("Ingrese un número entero válido.")
        return None

    # ── CRUD ─────────────────────────────────────────────────
    def crear(self):
        print(f"\n  {Color.info('─── Nuevo Estudiante ───')}")
        nombre = self.vista.pedir("Nombre del estudiante")
        if not nombre:
            self.vista.msg_error("El nombre no puede estar vacío.")
            return
        notas = self._pedir_notas()
        self._lista.append(Estudiante(nombre, notas))
        self.vista.msg_ok(f"Estudiante '{nombre}' registrado correctamente.")

    def listar(self):
        print(f"\n  {Color.info('─── Lista de Estudiantes ───')}")

        def color_fila(fila):
            prom = float(fila[3])
            if prom >= 9:   return Color.VERDE
            if prom >= 7:   return Color.AMARILLO
            return Color.ROJO

        filas = [
            [i, e.nombre, str(e.notas), e.promedio()]
            for i, e in enumerate(self._lista)
        ]
        self.vista.tabla(["ID", "Nombre", "Notas", "Promedio"], filas, color_fila)

        # Leyenda
        print(
            f"\n  Leyenda:  "
            f"{Color.VERDE}■ Excelente (≥9){Color.RESET}  "
            f"{Color.AMARILLO}■ Regular (7-8){Color.RESET}  "
            f"{Color.ROJO}■ Deficiente (<7){Color.RESET}"
        )

    def editar(self):
        print(f"\n  {Color.info('─── Editar Estudiante ───')}")
        self.listar()
        if not self._lista:
            return
        idx = self._id_valido()
        if idx is None:
            return
        est = self._lista[idx]
        print(f"\n  Editando: {Color.CIAN}{est.nombre}{Color.RESET}")
        nuevo_nombre = self.vista.pedir(f"Nuevo nombre (ENTER para mantener '{est.nombre}')")
        if nuevo_nombre:
            est.nombre = nuevo_nombre
        nuevas_notas_raw = self.vista.pedir("Nuevas notas (ENTER para mantener actuales)")
        if nuevas_notas_raw:
            try:
                est.notas = [float(n.strip()) for n in nuevas_notas_raw.split(",")]
            except ValueError:
                self.vista.msg_error("Formato de notas inválido. No se actualizaron.")
                return
        self.vista.msg_ok("Estudiante actualizado correctamente.")

    def eliminar(self):
        print(f"\n  {Color.info('─── Eliminar Estudiante ───')}")
        self.listar()
        if not self._lista:
            return
        idx = self._id_valido()
        if idx is None:
            return
        eliminado = self._lista.pop(idx)
        self.vista.msg_ok(f"Estudiante '{eliminado.nombre}' eliminado.")

    def ejecutar(self):
        while True:
            op = self.vista.menu(
                "Gestión de Estudiantes",
                {"1": "Crear estudiante", "2": "Listar estudiantes",
                 "3": "Editar estudiante"}
            )
            if   op == "1": self.crear()
            elif op == "2": self.listar()
            elif op == "3": self.editar()
            elif op == "0": break
            self.vista.pausa()
