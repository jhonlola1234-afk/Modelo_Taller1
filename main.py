import math

from colorama import Fore, Style, init

init(autoreset=True)


def mostrarError(mensajeError):
    print(Fore.RED + mensajeError)


def mostrarExito(mensajeExito):
    print(Fore.GREEN + mensajeExito)


def mostrarAdvertencia(mensajeAdvertencia):
    print(Fore.YELLOW + mensajeAdvertencia)


def mostrarMenuInventario():
    print(Fore.CYAN + Style.BRIGHT + "\nAlmacén Deportivo\n")
    print(Fore.BLUE + "1." + Style.RESET_ALL + " Registrar producto")
    print(Fore.BLUE + "2." + Style.RESET_ALL + " Registrar ingreso de unidades")
    print(Fore.BLUE + "3." + Style.RESET_ALL + " Registrar venta")
    print(Fore.BLUE + "4." + Style.RESET_ALL + " Ver inventario")
    print(Fore.BLUE + "5." + Style.RESET_ALL + " Ver precio promedio")
    print(Fore.BLUE + "6." + Style.RESET_ALL + " Salir")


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
                    mostrarError(f"Ingrese un número finito {condicionMinima}")
                    continue
        except ValueError:
            mostrarError(f"Ingrese {tipoEsperado} {condicionMinima}")
            continue

        if valorNumerico > 0 or (aceptaCero and valorNumerico == 0):
            return valorNumerico

        mostrarError(f"Ingrese {tipoEsperado} {condicionMinima}")


def registrarProductoEnInventario(productosPorCodigo):
    codigoProducto = solicitarCodigoProducto()

    if codigoProducto == "":
        mostrarError("El código no puede estar vacío.")
        return

    if codigoProducto in productosPorCodigo:
        mostrarError("Ya existe un producto con ese código.")
        return

    nombreProducto = input("Ingrese el nombre del producto: ").strip()
    if nombreProducto == "":
        mostrarError("El nombre no puede estar vacío.")
        return

    tallaProducto = input("Ingrese la talla: ").strip()
    if tallaProducto == "":
        mostrarError("La talla no puede estar vacía.")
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

    mostrarExito("Producto registrado correctamente.")


def registrarIngresoDeUnidades(productosPorCodigo):
    codigoProducto = solicitarCodigoProducto()

    if codigoProducto not in productosPorCodigo:
        mostrarError("No existe un producto con ese código.")
        return

    unidadesRecibidas = solicitarValorNumerico("¿Cuántas unidades ingresan? ",
                                               requiereEntero=True, aceptaCero=False)

    productoSeleccionado = productosPorCodigo[codigoProducto]
    productoSeleccionado["cantidad"] += unidadesRecibidas
    mostrarExito(f"Cantidad disponible: {productoSeleccionado['cantidad']}")


def registrarVentaDeProducto(productosPorCodigo):
    codigoProducto = solicitarCodigoProducto()

    if codigoProducto not in productosPorCodigo:
        mostrarError("No existe un producto con ese código.")
        return

    productoSeleccionado = productosPorCodigo[codigoProducto]
    unidadesVendidas = solicitarValorNumerico("¿Cuántas unidades desea vender? ",
                                              requiereEntero=True, aceptaCero=False)

    if unidadesVendidas > productoSeleccionado["cantidad"]:
        mostrarError(f"Unidades insuficientes. Disponibles: {productoSeleccionado['cantidad']}")
        return

    totalVenta = productoSeleccionado["precio"] * unidadesVendidas
    productoSeleccionado["cantidad"] -= unidadesVendidas

    mostrarExito(f"Total de la venta: ${totalVenta:.2f}")
    print("Cantidad restante:", productoSeleccionado["cantidad"])

    if productoSeleccionado["cantidad"] < 5:
        mostrarAdvertencia("Stock bajo")


def mostrarResumenInventario(productosPorCodigo):
    if len(productosPorCodigo) == 0:
        mostrarAdvertencia("El inventario está vacío.")
        return

    print(Fore.CYAN + Style.BRIGHT + "\nCódigo | Nombre | Talla | Precio | Cantidad | Aviso")

    for codigoProducto in productosPorCodigo:
        productoSeleccionado = productosPorCodigo[codigoProducto]
        alertaStock = ""

        if productoSeleccionado["cantidad"] < 5:
            alertaStock = Fore.YELLOW + "Stock bajo"

        print(codigoProducto, productoSeleccionado["nombre"], productoSeleccionado["talla"],
              f"${productoSeleccionado['precio']:.2f}", productoSeleccionado["cantidad"],
              alertaStock, sep=" | ")


def calcularPromedioDePrecios(productosPorCodigo):
    if len(productosPorCodigo) == 0:
        mostrarAdvertencia("Aún no se puede calcular el promedio. El inventario está vacío.")
        return

    totalPrecios = 0
    for codigoProducto in productosPorCodigo:
        totalPrecios += productosPorCodigo[codigoProducto]["precio"]

    promedioPrecio = totalPrecios / len(productosPorCodigo)
    mostrarExito(f"Precio promedio: ${promedioPrecio:.2f}")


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
                print(Fore.CYAN + "¡Gracias por usar Almacén Deportivo!")
                break
            case _:
                mostrarError("Opción inválida. Elija un número del 1 al 6.")


ejecutarControlInventario()