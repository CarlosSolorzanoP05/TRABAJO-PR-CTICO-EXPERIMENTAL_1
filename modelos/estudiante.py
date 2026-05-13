from core.interfaces import PromedioMixin


class Estudiante(PromedioMixin):
    def __init__(self, nombre: str, notas: list):
        self.nombre = nombre
        self.notas  = notas

    def promedio(self) -> float:
        return self.calcular_promedio(self.notas)

    def __str__(self):
        return (
            f"Nombre: {self.nombre.ljust(15)} | "
            f"Notas: {str(self.notas).ljust(18)} | "
            f"Promedio: {self.promedio()}"
        )
