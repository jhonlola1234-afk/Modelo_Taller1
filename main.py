import math


def mostrar_menu():
    print("\nAlmacén Deportivo\n")
    print("1. Registrar producto")
    print("2. Registrar ingreso de unidades")
    print("3. Registrar venta")
    print("4. Ver inventario")
    print("5. Ver precio promedio")
    print("6. Salir")


def leer_codigo():
    codigo = input("Ingrese el código del producto: ")
    return codigo.strip().upper()


def leer_numero(mensaje, es_entero, permite_cero):
    if es_entero:
        tipo = "un número entero"
    else:
        tipo = "un número decimal"

    if permite_cero:
        limite = "mayor o igual a cero"
    else:
        limite = "mayor que cero"

    while True:
        entrada = input(mensaje)

        try:
            if es_entero:
                numero = int(entrada)
            else:
                numero = float(entrada)
                if not math.isfinite(numero):
                    print("Ingrese un número finito", limite)
                    continue
        except ValueError:
            print("Ingrese", tipo, limite)
            continue

        if numero > 0 or (permite_cero and numero == 0):
            return numero

        print("Ingrese", tipo, limite)


def registrar_producto(inventario):
    codigo = leer_codigo()

    if codigo == "":
        print("El código no puede estar vacío.")
        return

    if codigo in inventario:
        print("Ya existe un producto con ese código.")
        return

    nombre = input("Ingrese el nombre del producto: ").strip()
    if nombre == "":
        print("El nombre no puede estar vacío.")
        return

    talla = input("Ingrese la talla: ").strip()
    if talla == "":
        print("La talla no puede estar vacía.")
        return

    precio = leer_numero("Ingrese el precio unitario: ",
                         es_entero=False, permite_cero=True)
    cantidad = leer_numero("Ingrese la cantidad inicial: ",
                           es_entero=True, permite_cero=True)

    inventario[codigo] = {
        "nombre": nombre,
        "talla": talla,
        "precio": precio,
        "cantidad": cantidad
    }

    print("Producto registrado correctamente.")


def registrar_ingreso(inventario):
    codigo = leer_codigo()

    if codigo not in inventario:
        print("No existe un producto con ese código.")
        return

    unidades = leer_numero("¿Cuántas unidades ingresan? ",
                           es_entero=True, permite_cero=False)

    producto = inventario[codigo]
    producto["cantidad"] += unidades
    print("Cantidad disponible:", producto["cantidad"])


def registrar_venta(inventario):
    codigo = leer_codigo()

    if codigo not in inventario:
        print("No existe un producto con ese código.")
        return

    producto = inventario[codigo]
    unidades = leer_numero("¿Cuántas unidades desea vender? ",
                           es_entero=True, permite_cero=False)

    if unidades > producto["cantidad"]:
        print("Unidades insuficientes. Disponibles:", producto["cantidad"])
        return

    total = producto["precio"] * unidades
    producto["cantidad"] -= unidades

    print(f"Total de la venta: ${total:.2f}")
    print("Cantidad restante:", producto["cantidad"])

    if producto["cantidad"] < 5:
        print("Stock bajo")


def ver_inventario(inventario):
    if len(inventario) == 0:
        print("El inventario está vacío.")
        return

    print("\nCódigo | Nombre | Talla | Precio | Cantidad | Aviso")

    for codigo in inventario:
        producto = inventario[codigo]
        aviso = ""

        if producto["cantidad"] < 5:
            aviso = "Stock bajo"

        print(codigo, producto["nombre"], producto["talla"],
              f"${producto['precio']:.2f}", producto["cantidad"],
              aviso, sep=" | ")


def ver_precio_promedio(inventario):
    if len(inventario) == 0:
        print("Aún no se puede calcular el promedio. El inventario está vacío.")
        return

    suma_precios = 0
    for codigo in inventario:
        suma_precios += inventario[codigo]["precio"]

    promedio = suma_precios / len(inventario)
    print(f"Precio promedio: ${promedio:.2f}")


def principal():
    inventario = {}

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        match opcion:
            case "1":
                registrar_producto(inventario)
            case "2":
                registrar_ingreso(inventario)
            case "3":
                registrar_venta(inventario)
            case "4":
                ver_inventario(inventario)
            case "5":
                ver_precio_promedio(inventario)
            case "6":
                print("¡Gracias por usar Almacén Deportivo!")
                break
            case _:
                print("Opción inválida. Elija un número del 1 al 6.")


principal()