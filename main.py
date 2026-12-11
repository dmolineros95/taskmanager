
import json
import os

ARCHIVO = "tasks.json"


# Cargar tareas
def cargar_tareas():
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            return json.load(archivo)

    return []


# Guardar tareas
def guardar_tareas(tareas):
    with open(ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(tareas, archivo, indent=4, ensure_ascii=False)


# Registrar tarea
def registrar_tarea(tareas):
    descripcion = input("Ingrese la descripcion: ").strip()

    if not descripcion:
        print("La descripcion no puede estar vacia.")
        return

    nueva_tarea = {
        "id": max([t["id"] for t in tareas], default=0) + 1,
        "descripcion": descripcion,
        "completada": False
    }

    tareas.append(nueva_tarea)
    guardar_tareas(tareas)

    print("Tarea registrada correctamente.")


# Consultar tareas
def consultar_tareas(tareas):
    print("\n======= LISTA DE TAREAS =======")

    if not tareas:
        print("No existen tareas.")
        return

    for tarea in tareas:
        estado = "Completada" if tarea["completada"] else "Pendiente"

        print(
            f'{tarea["id"]}. '
            f'{tarea["descripcion"]} - {estado}'
        )


# Completar tarea
def completar_tarea(tareas):
    consultar_tareas(tareas)

    if not tareas:
        return

    try:
        identificador = int(input("\nIngrese el ID: "))
    except ValueError:
        print("Debe ingresar un numero valido.")
        return

    for tarea in tareas:
        if tarea["id"] == identificador:

            if tarea["completada"]:
                print("Esta tarea ya estaba completada.")
                return

            tarea["completada"] = True
            guardar_tareas(tareas)

            print("Tarea completada correctamente.")
            return

    print("No se encontro la tarea.")


# Eliminar tarea
def eliminar_tarea(tareas):
    consultar_tareas(tareas)

    if not tareas:
        return

    try:
        identificador = int(input("\nIngrese el ID: "))
    except ValueError:
        print("Debe ingresar un numero valido.")
        return

    for tarea in tareas:
        if tarea["id"] == identificador:

            confirmacion = input(
                "Confirma eliminar esta tarea? (S/N): "
            ).strip().upper()

            if confirmacion == "S":
                tareas.remove(tarea)
                guardar_tareas(tareas)
                print("Tarea eliminada correctamente.")
            else:
                print("Operacion cancelada.")

            return

    print("No se encontro la tarea.")


# Menu principal
def mostrar_menu():
    print("\n================================")
    print("          TASK MANAGER")
    print("================================")
    print("1. Registrar tarea")
    print("2. Consultar tareas")
    print("3. Completar tarea")
    print("4. Eliminar tarea")
    print("5. Salir")
    print("================================")


# Iniciar sistema
def iniciar_sistema():

    tareas = cargar_tareas()

    while True:

        mostrar_menu()

        opcion = input("Selecciona una opcion: ")

        if opcion == "1":
            registrar_tarea(tareas)

        elif opcion == "2":
            consultar_tareas(tareas)

        elif opcion == "3":
            completar_tarea(tareas)

        elif opcion == "4":
            eliminar_tarea(tareas)

        elif opcion == "5":
            print("Gracias por utilizar TaskManager.")
            break

        else:
            print("Opcion incorrecta. Intenta nuevamente.")


if __name__ == "__main__":
    iniciar_sistema()

