class Cliente:
    """Clase que representa un cliente del restaurante."""

    def __init__(self, nombre, telefono):
        """Constructor de la clase Cliente."""
        self.nombre = nombre
        self.telefono = telefono

    def __str__(self):
        """Representación en texto del cliente."""
        return f"Cliente: {self.nombre} | Teléfono: {self.telefono}"