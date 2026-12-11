# Programa 1: Programación Tradicional

# Función para registrar los datos de la mascota
def registrar_mascota():
    """Solicita los datos de la mascota al usuario y los devuelve como diccionario"""
    print("--- Registro de Mascota ---")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = input("Ingrese la edad de la mascota: ")

    # Almacenamos los datos en un diccionario
    mascota = {
        "nombre": nombre,
        "especie": especie,
        "edad": edad
    }
    return mascota


# Función para mostrar los datos de la mascota
def mostrar_mascota(mascota):
    """Recibe un diccionario con los datos y los muestra en pantalla"""
    print("\n--- Información de la Mascota ---")
    print(f"Nombre:  {mascota['nombre']}")
    print(f"Especie: {mascota['especie']}")
    print(f"Edad:    {mascota['edad']} años")
    print("-" * 35)


# Función principal que ejecuta el programa
def main():
    """Función principal del programa"""
    print("=== SISTEMA DE GESTIÓN DE MASCOTAS ===")
    mi_mascota = registrar_mascota()
    mostrar_mascota(mi_mascota)


# Ejecutamos el programa
if __name__ == "__main__":
    main()