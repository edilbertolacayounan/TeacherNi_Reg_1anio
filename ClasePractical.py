# =============================================================================
# UNAN - León
# Laboratorio Práctico de Git y Python
# Archivo: ClasePractical.py
# Autor: Dayanara Romeros
# =============================================================================

def registrar_estudiante():
    """
    Función para capturar los datos básicos de un estudiante.
    """
    print("\n--- Registro de Estudiante ---")
    nombre = input("Ingrese el nombre completo del estudiante: ")
    carnet = input("Ingrese el número de carnet institucional: ")
    carrera = input("Ingrese la carrera: ")
    
    print("\n[Éxito] Datos registrados localmente:")
    print(f"Estudiante: {nombre} | Carnet: {carnet} | Carrera: {carrera}")
    return {"nombre": nombre, "carnet": carnet, "carrera": carrera}

def mostrar_menu():
    """
    Menú principal interactivo de la aplicación.
    """
    while True:
        print("\n=================================")
        print("    SISTEMA DE CONTROL ACADÉMICO ")
        print("=================================")
        print("1. Registrar nuevo estudiante")
        print("2. Salir del programa")
        
        opcion = input("\nSeleccione una opción (1-2): ")
        
        if opcion == "1":
            registrar_estudiante()
        elif opcion == "2":
            print("\nFinalizando el programa. ¡Muchas gracias!")
            break
        else:
            print("\n[Error] Opción no válida. Intente de nuevo.")

# Punto de entrada principal del script
if __name__ == "__main__":
    mostrar_menu()