# ==============================================
# Archivo: mascota.py
# Definición de la clase Mascota
# ==============================================

class Mascota:
    """Clase que representa una Mascota del mundo real"""

    # Constructor: método que se ejecuta al crear un objeto
    def __init__(self, nombre, especie, edad):
        # Atributos: datos que almacena cada mascota
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Método: muestra los datos de la mascota
    def mostrar_informacion(self):
        """Muestra en pantalla los datos de la mascota"""
        print(f"Nombre:  {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad:    {self.edad} años")

    # Método: simula que la mascota hace un sonido
    def hacer_sonido(self):
        """Muestra un mensaje genérico de sonido"""
        print(f"{self.nombre} hace un sonido ")
