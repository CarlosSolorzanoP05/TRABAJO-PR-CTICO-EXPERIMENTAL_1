from core.interfaces import ExportarMixin


class Reporte(ExportarMixin):
    def __init__(self, titulo: str, datos: list):
        self.titulo = titulo
        self.datos  = datos
