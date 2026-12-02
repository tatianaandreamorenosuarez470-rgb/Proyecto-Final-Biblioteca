#Interfaz
from pathlib import Path
import importlib.util
from importlib.machinery import SourceFileLoader


# CARGAR MODULOS
def cargar_modulo(nombre, ruta_archivo):
    cargador = SourceFileLoader(nombre, str(ruta_archivo))
    spec = importlib.util.spec_from_loader(nombre, cargador)

    if spec is None or spec.loader is None:
        raise ImportError("No se pudo cargar el modulo: " + nombre)

    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)

    return modulo


BASE_DIR = Path(__file__).resolve().parent

biblioteca = cargar_modulo("biblioteca", BASE_DIR / "Biblioteca")
validaciones = cargar_modulo("validaciones", BASE_DIR / "Validaciones")


# CREAR NOTA
def crear_nota():
    print("\n========== CREAR NOTA ==========")

    titulo = input("Ingrese el titulo: ")

    print("\nEscriba el contenido de la nota.")
    print("Para terminar, presione ENTER en una linea vacia.")

    lineas = []

    while True:
        linea = input()

        if linea == "":
            break

        lineas.append(linea)

    contenido = "\n".join(lineas)

    es_valido, error, datos = validaciones.validar_slot(titulo, contenido)

    if es_valido:
        slot = biblioteca.crear(
            datos["titulo"],
            datos["contenido"],
            datos["tipo"]
        )

        print("\nNota guardada correctamente.")
        print("ID:", slot["id"])

    else:
        print("\nError:", error)


# CONSULTAR NOTAS
def consultar_notas():
    print("\n========== NOTAS GUARDADAS ==========")

    notas = biblioteca.listar()

    if len(notas) == 0:
        print("No hay notas guardadas.")
    else:
        for nota in notas:
            print("\n--------------------------------")
            print("Titulo:", nota["titulo"])
            print("Contenido:")
            print(nota["contenido"])
            print("Tipo:", nota["tipo"])
            print("Fecha:", nota["fecha"])
            print("ID:", nota["id"])


# ELIMINAR NOTA
def eliminar_nota():
    print("\n========== ELIMINAR NOTA ==========")

    notas = biblioteca.listar()

    if len(notas) == 0:
        print("No hay notas guardadas para eliminar.")
        return

    print("\nNotas disponibles:")

    for nota in notas:
        print("\n--------------------------------")
        print("Titulo:", nota["titulo"])
        print("ID:", nota["id"])

    id_nota = input("\nIngrese el ID de la nota que desea eliminar: ")

    # Buscar la nota antes de eliminarla
    nota_encontrada = None

    for nota in notas:
        if nota["id"] == id_nota:
            nota_encontrada = nota
            break

    if nota_encontrada is None:
        print("\nNo se encontro ninguna nota con ese ID.")
        return

    print("\nNota seleccionada:", nota_encontrada["titulo"])
    confirmacion = input("¿Esta seguro de que desea eliminarla? (S/N): ")

    if confirmacion.strip().lower() == "s":
        nota_eliminada = biblioteca.borrar(id_nota)

        if nota_eliminada is not None:
            print("\nNota eliminada correctamente.")
    else:
        print("\nEliminacion cancelada. La nota sigue guardada.")

# MENU PRINCIPAL
def menu():
    opcion = ""

    while opcion != "4":
        print("\n================================")
        print("       BIBLIOTECA RUSTICA")
        print("================================")
        print("1. Crear una nueva nota")
        print("2. Consultar notas guardadas")
        print("3. Eliminar una nota")
        print("4. Salir")
        print("================================")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            crear_nota()

        elif opcion == "2":
            consultar_notas()

        elif opcion == "3":
            eliminar_nota()

        elif opcion == "4":
            print("\nGracias por utilizar Biblioteca Rustica.")

        else:
            print("\nOpcion incorrecta. Intente nuevamente.")


menu()
