# Almacén Deportivo

Aplicación de consola escrita en Python para practicar la administración básica del inventario de un almacén deportivo. Permite registrar productos, actualizar existencias mediante ingresos y ventas, consultar el inventario y calcular el precio promedio de los productos registrados.

## Requisitos

- Python 3.10 o posterior.
- Git, si se desea clonar el repositorio.

El programa usa `match/case`, disponible desde Python 3.10. Las dependencias indicadas en `requirements.txt` son `pandas`, `matplotlib` y `requests`; la versión actual del programa no las importa directamente, pero pueden instalarse junto con el proyecto.

## Instalación

Clona el repositorio y entra en su carpeta:

```bash
git clone https://github.com/jhonlola1234-afk/Modelo_Taller1.git
cd Modelo_Taller1
```

Crea un entorno virtual e instala las dependencias.

### Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### macOS o Linux

```bash
python3 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
```

## Ejecución

Desde la carpeta del proyecto:

### Windows (PowerShell)

```powershell
.\.venv\Scripts\python.exe .\main.py
```

### macOS o Linux

```bash
./.venv/bin/python main.py
```

## Uso del menú

Al iniciar, la aplicación presenta estas opciones:

1. **Registrar producto:** solicita código, nombre, talla, precio unitario y cantidad inicial. El código se normaliza a mayúsculas; no se permiten códigos repetidos ni campos de texto vacíos. El precio y la cantidad inicial pueden ser cero.
2. **Registrar ingreso de unidades:** aumenta la cantidad disponible de un producto existente. El código debe corresponder a un producto y las unidades ingresadas deben ser un entero mayor que cero.
3. **Registrar venta:** descuenta unidades de un producto existente, muestra el total de la venta y la cantidad restante. No permite vender más unidades de las disponibles.
4. **Ver inventario:** muestra los productos, sus tallas, precios y cantidades. Indica **Stock bajo** cuando quedan menos de cinco unidades.
5. **Ver precio promedio:** calcula la media aritmética de los precios unitarios de los productos registrados, sin ponderarla por sus cantidades.
6. **Salir:** termina la aplicación.

Los datos se mantienen solamente en memoria mientras el programa está en ejecución. Al salir, el inventario se pierde; actualmente no se guarda en archivos ni en una base de datos.

## Estructura del proyecto

```text
Modelo_Taller1/
├── main.py           # Menú y lógica del inventario
├── requirements.txt  # Dependencias de Python
└── README.md         # Descripción e instrucciones
```

El entorno virtual `.venv` es local y está excluido de Git mediante `.gitignore`. No es necesario subirlo al repositorio: cada usuario puede crearlo siguiendo las instrucciones de instalación.
