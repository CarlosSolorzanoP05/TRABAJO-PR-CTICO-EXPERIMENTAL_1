"""
controladores/menu_controlador.py
===================================
Controlador principal: orquesta los sub-controladores.
"""
from vistas.interfaz import InterfazConsola
from controladores.estudiante_controlador import EstudianteControlador
from controladores.usuario_controlador    import UsuarioControlador
from controladores.reporte_controlador    import ReporteControlador


class MenuControlador:

    def __init__(self):
        self.vista      = InterfazConsola()
        self.ctrl_est   = EstudianteControlador(self.vista)
        self.ctrl_usr   = UsuarioControlador(self.vista)

    def principal(self):
        while True:
            op = self.vista.menu(
                "Menú Principal",
                {
                    "1": "Gestión de Estudiantes",
                    "2": "Gestión de Usuarios",
                    "3": "Reportes de Notas",
                }
            )
            if   op == "1":
                self.ctrl_est.ejecutar()
            elif op == "2":
                self.ctrl_usr.ejecutar()
            elif op == "3":
                ReporteControlador(
                    self.vista,
                    self.ctrl_est._lista   # comparte la lista de estudiantes
                ).ejecutar()
            elif op == "0":
                print("\n  ¡Hasta luego!\n")
                break
