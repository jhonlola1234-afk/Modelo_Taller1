import math


def mostrarMenuInventario():
    print("\nAlmacén Deportivo\n")
    print("1. Registrar producto")
    print("2. Registrar ingreso de unidades")
    print("3. Registrar venta")
    print("4. Ver inventario")
    print("5. Ver precio promedio")
    print("6. Salir")


def solicitarCodigoProducto():
    codigoProducto = input("Ingrese el código del producto: ")
    return codigoProducto.strip().upper()


def solicitarValorNumerico(mensajeSolicitud, requiereEntero, aceptaCero):
    if requiereEntero:
        tipoEsperado = "un número entero"
    else:
        tipoEsperado = "un número decimal"

    if aceptaCero:
        condicionMinima = "mayor o igual a cero"
    else:
        condicionMinima = "mayor que cero"

    while True:
        datoIngresado = input(mensajeSolicitud)

        try:
            if requiereEntero:
                valorNumerico = int(datoIngresado)
            else:
                valorNumerico = float(datoIngresado)
                if not math.isfinite(valorNumerico):
                    print("Ingrese un número finito", condicionMinima)
                    continue
        except ValueError:
            print("Ingrese", tipoEsperado, condicionMinima)
            continue

        if valorNumerico > 0 or (aceptaCero and valorNumerico == 0):
            return valorNumerico

        print("Ingrese", tipoEsperado, condicionMinima)


def registrarProductoEnInventario(productosPorCodigo):
    codigoProducto = solicitarCodigoProducto()

    if codigoProducto == "":
        print("El código no puede estar vacío.")
        return

    if codigoProducto in productosPorCodigo:
        print("Ya existe un producto con ese código.")
        return

    nombreProducto = input("Ingrese el nombre del producto: ").strip()
    if nombreProducto == "":
        print("El nombre no puede estar vacío.")
        return

    tallaProducto = input("Ingrese la talla: ").strip()
    if tallaProducto == "":
        print("La talla no puede estar vacía.")
        return

    precioUnitario = solicitarValorNumerico("Ingrese el precio unitario: ",
                                            requiereEntero=False, aceptaCero=True)
    unidadesDisponibles = solicitarValorNumerico("Ingrese la cantidad inicial: ",
                                                 requiereEntero=True, aceptaCero=True)

    productosPorCodigo[codigoProducto] = {
        "nombre": nombreProducto,
        "talla": tallaProducto,
        "precio": precioUnitario,
        "cantidad": unidadesDisponibles
    }

    print("Producto registrado correctamente.")


def registrarIngresoDeUnidades(productosPorCodigo):
    codigoProducto = solicitarCodigoProducto()

    if codigoProducto not in productosPorCodigo:
        print("No existe un producto con ese código.")
        return

    unidadesRecibidas = solicitarValorNumerico("¿Cuántas unidades ingresan? ",
                                               requiereEntero=True, aceptaCero=False)

    productoSeleccionado = productosPorCodigo[codigoProducto]
    productoSeleccionado["cantidad"] += unidadesRecibidas
    print("Cantidad disponible:", productoSeleccionado["cantidad"])


def registrarVentaDeProducto(productosPorCodigo):
    codigoProducto = solicitarCodigoProducto()

    if codigoProducto not in productosPorCodigo:
        print("No existe un producto con ese código.")
        return

    productoSeleccionado = productosPorCodigo[codigoProducto]
    unidadesVendidas = solicitarValorNumerico("¿Cuántas unidades desea vender? ",
                                              requiereEntero=True, aceptaCero=False)

    if unidadesVendidas > productoSeleccionado["cantidad"]:
        print("Unidades insuficientes. Disponibles:", productoSeleccionado["cantidad"])
        return

    totalVenta = productoSeleccionado["precio"] * unidadesVendidas
    productoSeleccionado["cantidad"] -= unidadesVendidas

    print(f"Total de la venta: ${totalVenta:.2f}")
    print("Cantidad restante:", productoSeleccionado["cantidad"])

    if productoSeleccionado["cantidad"] < 5:
        print("Stock bajo")


def mostrarResumenInventario(productosPorCodigo):
    if len(productosPorCodigo) == 0:
        print("El inventario está vacío.")
        return

    print("\nCódigo | Nombre | Talla | Precio | Cantidad | Aviso")

    for codigoProducto in productosPorCodigo:
        productoSeleccionado = productosPorCodigo[codigoProducto]
        alertaStock = ""

        if productoSeleccionado["cantidad"] < 5:
            alertaStock = "Stock bajo"

        print(codigoProducto, productoSeleccionado["nombre"], productoSeleccionado["talla"],
              f"${productoSeleccionado['precio']:.2f}", productoSeleccionado["cantidad"],
              alertaStock, sep=" | ")


def calcularPromedioDePrecios(productosPorCodigo):
    if len(productosPorCodigo) == 0:
        print("Aún no se puede calcular el promedio. El inventario está vacío.")
        return

    totalPrecios = 0
    for codigoProducto in productosPorCodigo:
        totalPrecios += productosPorCodigo[codigoProducto]["precio"]

    promedioPrecio = totalPrecios / len(productosPorCodigo)
    print(f"Precio promedio: ${promedioPrecio:.2f}")


def ejecutarControlInventario():
    productosPorCodigo = {}

    while True:
        mostrarMenuInventario()
        opcionSeleccionada = input("Seleccione una opción: ").strip()

        match opcionSeleccionada:
            case "1":
                registrarProductoEnInventario(productosPorCodigo)
            case "2":
                registrarIngresoDeUnidades(productosPorCodigo)
            case "3":
                registrarVentaDeProducto(productosPorCodigo)
            case "4":
                mostrarResumenInventario(productosPorCodigo)
            case "5":
                calcularPromedioDePrecios(productosPorCodigo)
            case "6":
                print("¡Gracias por usar Almacén Deportivo!")
                break
            case _:
                print("Opción inválida. Elija un número del 1 al 6.")


ejecutarControlInventario()