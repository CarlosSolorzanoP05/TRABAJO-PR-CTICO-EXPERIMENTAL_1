from core.interfaces import ValidacionMixin


class Usuario(ValidacionMixin):
    def __init__(self, username: str, email: str, edad: int):
        self.username = username
        self.email    = email
        self.edad     = edad

    def __str__(self):
        return (
            f"User: {self.username.ljust(12)} | "
            f"Email: {self.email.ljust(25)} | "
            f"Edad: {self.edad}"
        )
