"""
controladores/reporte_controlador.py
======================================
Genera reportes JSON y CSV a partir de los datos de estudiantes.
No implementa CRUDInterface (no es una entidad editable).
"""
from core.colores import Color
from modelos.reporte import Reporte
from vistas.interfaz import InterfazConsola


class ReporteControlador:

    def __init__(self, vista: InterfazConsola, estudiantes: list):
        self.vista        = vista
        self.estudiantes  = estudiantes   # referencia compartida

    def ejecutar(self):
        InterfazConsola.limpiar()
        data = [
            {"Nombre": e.nombre, "Promedio": e.promedio()}
            for e in self.estudiantes
        ]
        rep = Reporte("Reporte de Notas", data)

        print(Color.titulo("Reporte de Notas"))

        if not data:
            self.vista.msg_advertencia("No hay estudiantes registrados aún.")
            self.vista.pausa()
            return

        print(f"\n{Color.AMARILLO}{Color.NEGRITA}── JSON ──────────────────────────{Color.RESET}")
        print(Color.info(rep.exportar_json(data)))

        print(f"\n{Color.AMARILLO}{Color.NEGRITA}── CSV ───────────────────────────{Color.RESET}")
        print(Color.info(rep.exportar_csv(data)))

        self.vista.pausa()
