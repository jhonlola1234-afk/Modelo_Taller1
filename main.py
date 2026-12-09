def mostrar_menu():
    print("\nAlmacén Deportivo")
    print("1. Registrar producto")
    print("2. Registrar ingreso de unidades")
    print("3. Registrar venta")
    print("4. Ver inventario")
    print("5. Ver precio promedio")
    print("6. Salir")


def principal():
    opcion = ""

    while opcion != "6":
        mostrar_menu()
        opcion = input("Elige una opción del 1 al 6: ").strip()

        if opcion == "1":
            print("Elegiste registrar un producto.")
        elif opcion == "2":
            print("Elegiste registrar un ingreso de unidades.")
        elif opcion == "3":
            print("Elegiste registrar una venta.")
        elif opcion == "4":
            print("Elegiste ver el inventario.")
        elif opcion == "5":
            print("Elegiste ver el precio promedio.")
        elif opcion == "6":
            print("¡Hasta luego!")
        else:
            print("Opción inválida. Elige un número del 1 al 6.")


principal()