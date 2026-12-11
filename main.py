productos = {}


def menu():
    print("\n--- ALMACÉN DEPORTIVO ---")
    print("1. Registrar producto")
    print("2. Ingresar unidades")
    print("3. Registrar venta")
    print("4. Ver inventario")
    print("5. Ver precio promedio")
    print("6. Salir")


def registrar_producto():
    codigo = input("Ingrese el código: ").strip().upper()

    if codigo == "":
        print("El código no puede estar vacío.")
        return

    if codigo in productos:
        print("El producto ya existe.")
        return

    nombre = input("Ingrese el nombre: ").strip()
    talla = input("Ingrese la talla: ").strip()

    if nombre == "" or talla == "":
        print("Debe completar todos los campos.")
        return

    precio = float(input("Ingrese el precio: "))
    cantidad = int(input("Ingrese la cantidad: "))

    if precio <= 0 or cantidad < 0:
        print("Precio o cantidad inválidos.")
        return

    productos[codigo] = {
        "nombre": nombre,
        "talla": talla,
        "precio": precio,
        "cantidad": cantidad
    }

    print("Producto registrado correctamente.")


def ingresar_unidades():
    codigo = input("Ingrese el código: ").strip().upper()

    if codigo in productos:
        cantidad = int(input("Cantidad a ingresar: "))

        if cantidad > 0:
            productos[codigo]["cantidad"] += cantidad
            print("Unidades ingresadas correctamente.")
        else:
            print("Cantidad inválida.")
    else:
        print("El producto no existe.")


def registrar_venta():
    codigo = input("Ingrese el código: ").strip().upper()

    if codigo in productos:
        cantidad = int(input("Cantidad a vender: "))

        if cantidad <= 0:
            print("Cantidad inválida.")

        elif cantidad > productos[codigo]["cantidad"]:
            print("No hay suficientes unidades.")

        else:
            total = productos[codigo]["precio"] * cantidad
            productos[codigo]["cantidad"] -= cantidad

            print("Venta realizada correctamente.")
            print("Total a pagar: $", total)

            if productos[codigo]["cantidad"] < 5:
                print("¡Stock bajo!")
    else:
        print("El producto no existe.")


def ver_inventario():
    if len(productos) == 0:
        print("El inventario está vacío.")
        return

    for codigo, producto in productos.items():
        print("\nCódigo:", codigo)
        print("Nombre:", producto["nombre"])
        print("Talla:", producto["talla"])
        print("Precio: $", producto["precio"])
        print("Cantidad:", producto["cantidad"])

        if producto["cantidad"] < 5:
            print("¡Stock bajo!")


def ver_promedio():
    if len(productos) == 0:
        print("No hay productos registrados.")
        return

    suma = 0

    for producto in productos.values():
        suma += producto["precio"]

    promedio = suma / len(productos)

    print("Precio promedio: $", round(promedio, 2))


while True:
    menu()
    opcion = input("Seleccione una opción: ")

    try:
        if opcion == "1":
            registrar_producto()

        elif opcion == "2":
            ingresar_unidades()

        elif opcion == "3":
            registrar_venta()

        elif opcion == "4":
            ver_inventario()

        elif opcion == "5":
            ver_promedio()

        elif opcion == "6":
            print("Gracias por utilizar el programa.")
            break

        else:
            print("Opción inválida.")

    except ValueError:
        print("Debe ingresar un valor numérico válido.")