# Definición de la clase
class Libro:
    # Método constructor con 3 atributos
    def __init__(self, titulo, autor, genero):
        self.titulo = titulo
        self.autor = autor
        self.genero = genero

    # Método 1: mostrar información del libro
    def informacion(self):
        return f"📖 Título: {self.titulo} | Autor: {self.autor} | Género: {self.genero}"

    # Método 2: mensaje de lectura
    def leer(self):
        return f"📖 Estás leyendo: {self.titulo} de {self.autor}."


# Crear dos objetos diferentes
libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", "Realismo mágico")
libro2 = Libro("El principito", "Antoine de Saint-Exupéry", "Fábula")

# Ejecutar y mostrar resultados
print(libro1.informacion())
print(libro2.informacion())
print()
print(libro1.leer())
print(libro2.leer())