# TPI Programación 1: Sistema de Control de Inventario

Trabajo Práctico Integrador de la Tecnicatura Universitaria en Programación a Distancia (UTN).

- **Estudiantes:** Ahumada Cristian - Ahumada Tomas
- **Profesor:** Rigoni Cinthia
- **Tutor:** Zabala Martina
- **Repositorio:** https://github.com/cusquitonet/programacion
- **Video explicativo:** https://youtu.be/YW4W62ykZwo

## Descripción

Programa de consola en Python que permite controlar el inventario de una ferretería: cargar herramientas, consultar y actualizar su stock y detectar productos agotados. Los datos se guardan en una base de datos SQLite (`inventario.db`) en la carpeta del proyecto y se conservan al cerrar el programa.

La tabla `herramientas` almacena el nombre y el stock de cada producto. La base de datos y la tabla se crean automáticamente al iniciar el programa.

## Menú

| Opción | Función | Qué hace |
|---|---|---|
| 1 | `cargar_herramientas` | Carga múltiple de herramientas con su stock inicial |
| 2 | `mostrar_inventario` | Lista todas las herramientas con su stock |
| 3 | `consultar_stock` | Busca una herramienta por nombre y muestra su stock |
| 4 | `reporte_agotados` | Lista las herramientas con stock cero |
| 5 | `alta_producto` | Agrega una herramienta nueva |
| 6 | `actualizar_stock` | Registra una venta o un ingreso de unidades |
| 7 | (en `main`) | Sale del programa |

## Estructura del proyecto

| Archivo | Contenido |
|---|---|
| `main.py` | `main()` y `mostrar_menu()`: abre la base de datos, muestra el menú y captura los errores con `try/except` |
| `logica_negocio.py` | Funciones de las opciones 1 a 6 |
| `base_datos.py` | Creación de la tabla y operaciones de consulta, alta y actualización de stock |
| `funciones_auxiliares.py` | Validaciones de nombres, opciones, stock y conversión a entero |

## Manejo de errores

- Las reglas de negocio (nombre vacío o duplicado, stock negativo, unidades menores o iguales a cero, venta mayor al stock, opción fuera de rango) se validan con `raise ValueError`.
- Las conversiones a entero se capturan con `try/except`.
- En la opción 1 el error se captura dentro de la función y se vuelve a pedir solo el dato inválido. En las opciones 3, 5 y 6 el error sube hasta el `except` de `main()`, que muestra el motivo y vuelve al menú.
- Los casos informativos (inventario vacío, herramienta inexistente, tipo de movimiento inválido) se resuelven con una condición y un mensaje.
- Un dato inválido nunca deja datos a medias ni modifica el stock.

## Cómo ejecutarlo

Requiere Python 3 [version 3.14]. Desde la carpeta del proyecto:

```
python main.py
```

Los archivos `.py` deben estar en la misma carpeta. No hace falta instalar paquetes adicionales: SQLite forma parte de Python.

## Restricciones del trabajo

La información persistente se almacena en SQLite en lugar de una colección en memoria. Las validaciones y el menú conservan el funcionamiento del programa original.
