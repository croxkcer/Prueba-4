
atletas = []


def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar atleta")
    print("2. Buscar atleta")
    print("3. Eliminar atleta")
    print("4. Actualizar estado")
    print("5. Mostrar atletas")
    print("6. Salir")
    print("====================================")


def leer_opcion():
    while True:
        try:
            opcion = int(input("Seleccione una opción (1-6): "))

            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Error: debe ingresar un número entre 1 y 6.")

        except ValueError:
            print("Error: debe ingresar un número entero.")


def validar_nombre(nombre):
    return nombre.strip() != ""


def validar_edad(edad):
    try:
        edad = int(edad)
        return edad > 0
    except ValueError:
        return False


def validar_rendimiento(rendimiento):
    try:
        rendimiento = float(rendimiento)
        return 0.0 <= rendimiento <= 10.0
    except ValueError:
        return False


def agregar_atleta(lista):
    nombre = input("Ingrese el nombre completo del atleta: ")

    if not validar_nombre(nombre):
        print("Error: el nombre no puede estar vacío.")
        return

    edad = input("Ingrese la edad del atleta: ")

    if not validar_edad(edad):
        print("Error: la edad debe ser un entero mayor que cero.")
        return

    rendimiento = input("Ingrese el rendimiento (0.0 - 10.0): ")

    if not validar_rendimiento(rendimiento):
        print("Error: el rendimiento debe estar entre 0.0 y 10.0.")
        return

    nuevo_atleta = {
        "nombre": nombre.strip(),
        "edad": int(edad),
        "rendimiento": float(rendimiento),
        "activo": False
    }

    lista.append(nuevo_atleta)

    print("Atleta registrado correctamente.")


def buscar_atleta(lista, nombre):
    for i in range(len(lista)):
        if lista[i]["nombre"] == nombre:
            return i

    return -1


def eliminar_atleta(lista):
    nombre = input("Ingrese el nombre del atleta que desea eliminar: ")

    posicion = buscar_atleta(lista, nombre)

    if posicion != -1:
        del lista[posicion]
        print("Atleta eliminado correctamente.")
    else:
        print(f"El atleta '{nombre}' no se encuentra registrado.")


def actualizar_estado(lista):
    for atleta in lista:

        if atleta["rendimiento"] >= 7.5:
            atleta["activo"] = True
        else:
            atleta["activo"] = False

    print("Estados de los atletas actualizados correctamente.")


def mostrar_atletas(lista):
    actualizar_estado(lista)

    print("\n========== LISTA DE ATLETAS ==========")

    if len(lista) == 0:
        print("No hay atletas registrados.")
        return

    for atleta in lista:

        print("\nNombre:", atleta["nombre"])
        print("Edad:", atleta["edad"])
        print("Rendimiento:", atleta["rendimiento"])

        if atleta["activo"]:
            print("Estado: ACTIVO")
        else:
            print("Estado: INACTIVO")

        print("*" * 44)


def principal():
    while True:

        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            agregar_atleta(atletas)

        elif opcion == 2:
            nombre = input("Ingrese el nombre del atleta que desea buscar: ")

            posicion = buscar_atleta(atletas, nombre)

            if posicion != -1:
                print("\nAtleta encontrado:")
                print("Posición:", posicion)
                print("Nombre:", atletas[posicion]["nombre"])
                print("Edad:", atletas[posicion]["edad"])
                print("Rendimiento:", atletas[posicion]["rendimiento"])
                print("Activo:", atletas[posicion]["activo"])
            else:
                print(f"El atleta '{nombre}' no se encuentra registrado.")

        elif opcion == 3:
            eliminar_atleta(atletas)

        elif opcion == 4:
            actualizar_estado(atletas)

        elif opcion == 5:
            mostrar_atletas(atletas)

        elif opcion == 6:
            print("\nGracias por usar el sistema. Vuelva Pronto")
            break


principal()
