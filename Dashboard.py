import os
import subprocess

# Esta función muestra el código de un script seleccionado
def mostrar_codigo(ruta_script):
    ruta_script_absoluta = os.path.abspath(ruta_script)
    try:
        with open(ruta_script_absoluta, 'r') as archivo:
            codigo = archivo.read()
            print(f"\n--- Código de {ruta_script} ---\n")
            print(codigo)
            return codigo
    except FileNotFoundError:
        print("El archivo no se encontró.")
        return None
    except Exception as e:
        print(f"Ocurrió un error al leer el archivo: {e}")
        return None

# Esta función ejecuta el script seleccionado en otra ventana
def ejecutar_codigo(ruta_script):
    try:
        if os.name == 'nt':  # Windows
            subprocess.Popen(['cmd', '/k', 'python', ruta_script])
        else:  # Linux/Mac
            subprocess.Popen(['xterm', '-hold', '-e', 'python3', ruta_script])
    except Exception as e:
        print(f"Ocurrió un error al ejecutar el código: {e}")

# Menú principal adaptado a tus necesidades personales
def mostrar_menu():
    ruta_base = os.path.dirname(__file__)

    # Aquí cambiamos las "unidades" por categorías de trabajo
    unidades = {
        '1': 'tareas',
        '2': 'practicas',
        '3': 'cuestionarios',
        '4': 'proyectos'
    }

    while True:
        print("\n DASHBOARD PERSONAL - PROGRAMACIÓN ORIENTADA A OBJETOS")
        print("Organizador de trabajos y actividades\n")

        for key in unidades:
            print(f"{key} - {unidades[key].capitalize()}")
        print("0 - Salir")

        eleccion_unidad = input("Elige una categoría o '0' para salir: ")
        if eleccion_unidad == '0':
            print("Saliendo del programa.")
            break
        elif eleccion_unidad in unidades:
            mostrar_sub_menu(os.path.join(ruta_base, unidades[eleccion_unidad]))
        else:
            print("Opción no válida. Intenta de nuevo.")

# Submenú que muestra subcarpetas dentro de cada categoría
def mostrar_sub_menu(ruta_unidad):
    if not os.path.exists(ruta_unidad):
        print(" La carpeta no existe todavía.")
        input("Presiona Enter para volver...")
        return

    sub_carpetas = [f.name for f in os.scandir(ruta_unidad) if f.is_dir()]

    while True:
        print("\n Subcarpetas disponibles")
        for i, carpeta in enumerate(sub_carpetas, start=1):
            print(f"{i} - {carpeta}")
        print("0 - Regresar al menú principal")

        eleccion_carpeta = input("Elige una subcarpeta o '0' para regresar: ")
        if eleccion_carpeta == '0':
            break
        else:
            try:
                eleccion_carpeta = int(eleccion_carpeta) - 1
                if 0 <= eleccion_carpeta < len(sub_carpetas):
                    mostrar_scripts(os.path.join(ruta_unidad, sub_carpetas[eleccion_carpeta]))
                else:
                    print("Opción no válida.")
            except ValueError:
                print("Opción no válida.")

# Muestra los scripts dentro de una subcarpeta
def mostrar_scripts(ruta_sub_carpeta):
    scripts = [f.name for f in os.scandir(ruta_sub_carpeta) if f.is_file() and f.name.endswith('.py')]

    while True:
        print("\n Scripts disponibles")
        for i, script in enumerate(scripts, start=1):
            print(f"{i} - {script}")
        print("0 - Regresar")
        print("9 - Menú principal")

        eleccion_script = input("Elige un script para ver y ejecutar: ")
        if eleccion_script == '0':
            break
        elif eleccion_script == '9':
            return
        else:
            try:
                eleccion_script = int(eleccion_script) - 1
                if 0 <= eleccion_script < len(scripts):
                    ruta_script = os.path.join(ruta_sub_carpeta, scripts[eleccion_script])
                    codigo = mostrar_codigo(ruta_script)
                    if codigo:
                        ejecutar = input("¿Desea ejecutar el script? (1: Sí, 0: No): ")
                        if ejecutar == '1':
                            ejecutar_codigo(ruta_script)
                        else:
                            print("No se ejecutó el script.")
                        input("\nPresiona Enter para continuar...")
                else:
                    print("Opción no válida.")
            except ValueError:
                print("Opción no válida.")

# Ejecuta el dashboard
if __name__ == "__main__":
    mostrar_menu()