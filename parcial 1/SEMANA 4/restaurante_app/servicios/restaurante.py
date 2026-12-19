from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    """Clase que gestiona los productos y clientes del restaurante."""

    def __init__(self, nombre_restaurante):
        """Constructor: inicializa listas vacías de productos y clientes."""
        self.nombre_restaurante = nombre_restaurante
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        """Agrega un nuevo producto al menú."""
        if isinstance(producto, Producto):
            self.productos.append(producto)
            print(f"✅ Producto '{producto.nombre}' agregado correctamente.")
        else:
            print("❌ El objeto no es un producto válido.")

    def agregar_cliente(self, cliente):
        """Registra un nuevo cliente en el sistema."""
        if isinstance(cliente, Cliente):
            self.clientes.append(cliente)
            print(f"✅ Cliente '{cliente.nombre}' registrado correctamente.")
        else:
            print("❌ El objeto no es un cliente válido.")

    def mostrar_menu(self):
        """Muestra todos los productos disponibles."""
        print(f"\n🍽️  MENÚ DE {self.nombre_restaurante.upper()}")
        if not self.productos:
            print("No hay productos registrados.")
            return
        for producto in self.productos:
            print(f"- {producto}")

    def mostrar_clientes(self):
        """Muestra todos los clientes registrados."""
        print(f"\n📋 CLIENTES REGISTRADOS EN {self.nombre_restaurante.upper()}")
        if not self.clientes:
            print("No hay clientes registrados.")
            return
        for cliente in self.clientes:
            print(f"- {cliente}")