from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    """Punto de arranque del programa."""
    print("=" * 50)
    print("      SISTEMA DE GESTIÓN DE RESTAURANTE")
    print("=" * 50)

    # 1. Crear el servicio principal del restaurante
    mi_restaurante = Restaurante("El Buen Sabor")

    # 2. Crear productos
    producto1 = Producto("Arroz con Pollo", 8.50, "Plato principal")
    producto2 = Producto("Ensalada César", 5.25, "Entrada")
    producto3 = Producto("Jugo de Naranja", 2.00, "Bebida")

    # 3. Agregar productos al restaurante
    mi_restaurante.agregar_producto(producto1)
    mi_restaurante.agregar_producto(producto2)
    mi_restaurante.agregar_producto(producto3)

    # 4. Crear clientes
    cliente1 = Cliente("María López", "0987654321")
    cliente2 = Cliente("Juan Pérez", "0912345678")

    # 5. Registrar clientes en el restaurante
    mi_restaurante.agregar_cliente(cliente1)
    mi_restaurante.agregar_cliente(cliente2)

    # 6. Mostrar toda la información registrada
    mi_restaurante.mostrar_menu()
    mi_restaurante.mostrar_clientes()

    print("\n" + "=" * 50)
    print("      Programa finalizado con éxito ✅")
    print("=" * 50)


# Ejecutar el programa
if __name__ == "__main__":
    main()