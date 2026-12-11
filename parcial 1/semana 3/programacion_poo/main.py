# ==============================================
# Archivo: main.py
# Programa principal que usa la clase Mascota
# ==============================================

from mascota import Mascota


def main():
    """Función principal del programa"""
    print("=== SISTEMA DE GESTIÓN DE MASCOTAS (POO) ===")

    # Creación del primer objeto de tipo Mascota
    print("\n--- Mascota 1 ---")
    mascota1 = Mascota("Luna", "Perro", 3)
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    # Creación del segundo objeto de tipo Mascota
    print("\n--- Mascota 2 ---")
    mascota2 = Mascota("Mishi", "Gato", 2)
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()

    print("\n✅ Programa finalizado con éxito")


# Ejecutamos el programa
if __name__ == "__main__":
    main()