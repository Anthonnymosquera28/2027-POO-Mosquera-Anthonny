class Producto:
    """Clase que representa un producto del restaurante (plato o bebida)."""

    def __init__(self, nombre, precio, categoria):
        """Constructor de la clase Producto."""
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria  # Ej: "Plato principal", "Bebida", "Postre"

    def __str__(self):
        """Representación en texto del producto."""
        return f"{self.categoria}: {self.nombre} - ${self.precio:.2f}"