"""
core/interfaces.py
==================
Define la interfaz CRUD base y los Mixins reutilizables.
Todos los controladores deben implementar CRUDInterface.
"""
import json
from abc import ABC, abstractmethod


# ─────────────────────────────────────────────
#  INTERFAZ CRUD  (contrato que deben cumplir
#  todos los controladores de entidad)
# ─────────────────────────────────────────────
class CRUDInterface(ABC):
    """Interfaz base: cualquier controlador que maneje entidades
    debe implementar estos cuatro métodos."""

    @abstractmethod
    def crear(self):
        """Solicitar datos y crear un nuevo registro."""
        ...

    @abstractmethod
    def listar(self):
        """Mostrar todos los registros con formato y colores."""
        ...

    @abstractmethod
    def editar(self):
        """Buscar un registro por ID y modificarlo."""
        ...

    @abstractmethod
    def eliminar(self):
        """Buscar un registro por ID y eliminarlo."""
        ...


# ─────────────────────────────────────────────
#  MIXINS
# ─────────────────────────────────────────────
class PromedioMixin:
    """Mixin para cálculo de promedio de notas."""

    def calcular_promedio(self, notas: list) -> float:
        if not isinstance(notas, list):
            raise TypeError("Las notas deben estar en una lista.")
        if len(notas) == 0:
            return 0.0
        for nota in notas:
            if not isinstance(nota, (int, float)):
                raise ValueError(f"La nota '{nota}' no es un número válido.")
        return round(sum(notas) / len(notas), 2)


class ValidacionMixin:
    """Mixin para validar email y edad de un Usuario."""

    def validar_email(self, correo: str) -> bool:
        """Retorna True si el correo tiene '@' y termina en '.com'."""
        return "@" in correo and correo.endswith(".com")

    def validar_edad(self, edad) -> bool:
        """Retorna True si la edad es un entero >= 18."""
        try:
            return int(edad) >= 18
        except (ValueError, TypeError):
            return False


class ExportarMixin:
    """Mixin para exportar datos a JSON y CSV."""

    def exportar_json(self, datos: list) -> str:
        return json.dumps(datos, indent=4, ensure_ascii=False)

    def exportar_csv(self, datos: list) -> str:
        if not datos:
            return ""
        try:
            columnas = ",".join(datos[0].keys())
            filas = [",".join(str(v) for v in r.values()) for r in datos]
            return f"{columnas}\n" + "\n".join(filas)
        except Exception:
            return "Error al formatear CSV."
