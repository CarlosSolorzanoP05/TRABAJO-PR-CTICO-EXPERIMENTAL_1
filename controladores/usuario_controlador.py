"""
controladores/usuario_controlador.py
======================================
Implementa CRUDInterface para la entidad Usuario.

Reglas de validación:
  • Email inválido  → se le permite corregirlo en el mismo campo (bucle)
  • Edad < 18       → mensaje claro + salida del flujo de creación (no se registra)
"""
from core.interfaces import CRUDInterface
from core.colores import Color
from modelos.usuario import Usuario
from vistas.interfaz import InterfazConsola


class UsuarioControlador(CRUDInterface):

    def __init__(self, vista: InterfazConsola):
        self.vista = vista
        self._lista: list[Usuario] = []

    # ── helpers ───────────────────────────────────────────────
    def _pedir_email_valido(self) -> str | None:
        """Pide el email con reintentos; el usuario puede corregirlo aquí mismo."""
        tmp = Usuario.__new__(Usuario)   # instancia vacía para usar el mixin
        Usuario.__init__(tmp, "", "", 0)

        while True:
            email = self.vista.pedir("Email")
            if tmp.validar_email(email):
                # Verificar que no esté duplicado
                if any(u.email.lower() == email.lower() for u in self._lista):
                    self.vista.msg_error(
                        f"El correo '{email}' ya está registrado. "
                        "Ingrese uno diferente."
                    )
                    # sigue en el bucle para que lo corrija
                    continue
                return email
            else:
                self.vista.msg_error(
                    "Correo inválido. Debe contener '@' y terminar en '.com'  "
                    "— corrígelo aquí:"
                )
                # No retorna None: vuelve a pedir en el mismo flujo

    def _pedir_edad_valida(self) -> int | None:
        """Pide la edad; si es < 18 avisa y retorna None (sale del flujo de creación)."""
        tmp = Usuario.__new__(Usuario)
        Usuario.__init__(tmp, "", "", 0)

        raw = self.vista.pedir("Edad")
        if tmp.validar_edad(raw):
            return int(raw)

        # Edad inválida: informar y salir
        try:
            edad_num = int(raw)
            if edad_num < 18:
                self.vista.msg_error(
                    f"Edad inválida: {edad_num} años. "
                    "Solo se permiten usuarios mayores de edad (≥ 18)."
                )
            else:
                self.vista.msg_error("Edad inválida. Ingrese un número entero.")
        except ValueError:
            self.vista.msg_error("Edad inválida. Ingrese un número entero.")

        print(f"\n  {Color.AMARILLO}El registro fue cancelado por edad no permitida.{Color.RESET}")
        return None

    def _id_valido(self, prompt="ID del usuario") -> int | None:
        raw = self.vista.pedir(prompt)
        try:
            idx = int(raw)
            if 0 <= idx < len(self._lista):
                return idx
            self.vista.msg_error(f"ID fuera de rango. Existen {len(self._lista)} usuario(s).")
        except ValueError:
            self.vista.msg_error("Ingrese un número entero válido.")
        return None

    # ── CRUD ─────────────────────────────────────────────────
    def crear(self):
        print(f"\n  {Color.info('─── Nuevo Usuario ───')}")

        username = self.vista.pedir("Nombre de usuario")
        if not username:
            self.vista.msg_error("El nombre de usuario no puede estar vacío.")
            return

        email = self._pedir_email_valido()
        if email is None:
            return  # email inválido no resuelto

        edad = self._pedir_edad_valida()
        if edad is None:
            return  # edad < 18 → cancelar registro

        self._lista.append(Usuario(username, email, edad))
        self.vista.msg_ok(f"Usuario '{username}' registrado correctamente.")

    def listar(self):
        print(f"\n  {Color.info('─── Lista de Usuarios ───')}")

        def color_fila(fila):
            edad = int(fila[3])
            if edad >= 30: return Color.CIAN
            if edad >= 18: return Color.VERDE
            return Color.ROJO

        filas = [
            [i, u.username, u.email, u.edad]
            for i, u in enumerate(self._lista)
        ]
        self.vista.tabla(["ID", "Usuario", "Email", "Edad"], filas, color_fila)

        print(
            f"\n  Leyenda:  "
            f"{Color.CIAN}■ Senior (≥30){Color.RESET}  "
            f"{Color.VERDE}■ Adulto (18-29){Color.RESET}"
        )

    def editar(self):
        print(f"\n  {Color.info('─── Editar Usuario ───')}")
        self.listar()
        if not self._lista:
            return
        idx = self._id_valido()
        if idx is None:
            return
        usr = self._lista[idx]
        print(f"\n  Editando: {Color.CIAN}{usr.username}{Color.RESET}")

        nuevo_user = self.vista.pedir(f"Nuevo username (ENTER para mantener '{usr.username}')")
        if nuevo_user:
            usr.username = nuevo_user

        # Email: si se ingresa algo, validarlo con reintentos
        nuevo_email = self.vista.pedir(f"Nuevo email (ENTER para mantener '{usr.email}')")
        if nuevo_email:
            tmp = Usuario.__new__(Usuario)
            Usuario.__init__(tmp, "", "", 0)
            while not tmp.validar_email(nuevo_email):
                self.vista.msg_error(
                    "Correo inválido. Debe contener '@' y terminar en '.com' — corrígelo:"
                )
                nuevo_email = self.vista.pedir("Email")
            # Verificar duplicado (excluyendo al propio usuario)
            if any(u.email.lower() == nuevo_email.lower() for j, u in enumerate(self._lista) if j != idx):
                self.vista.msg_error(f"El correo '{nuevo_email}' ya está en uso.")
            else:
                usr.email = nuevo_email

        self.vista.msg_ok("Usuario actualizado correctamente.")

    def eliminar(self):
        print(f"\n  {Color.info('─── Eliminar Usuario ───')}")
        self.listar()
        if not self._lista:
            return
        idx = self._id_valido()
        if idx is None:
            return
        eliminado = self._lista.pop(idx)
        self.vista.msg_ok(f"Usuario '{eliminado.username}' eliminado.")

    def ejecutar(self):
        while True:
            op = self.vista.menu(
                "Gestión de Usuarios",
                {"1": "Crear usuario", "2": "Listar usuarios",
                 "3": "Editar usuario"}
            )
            if   op == "1": self.crear()
            elif op == "2": self.listar()
            elif op == "3": self.editar()
            elif op == "0": break
            self.vista.pausa()
