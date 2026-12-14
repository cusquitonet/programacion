from funciones_auxiliares import validar_nombre
from funciones_auxiliares import validar_nombre_nuevo
from funciones_auxiliares import validar_stock
from funciones_auxiliares import validar_entero_positivo
from funciones_auxiliares import convertir_entero
from base_datos import agregar_herramienta
from base_datos import buscar_herramienta
from base_datos import listar_herramientas
from base_datos import actualizar_stock

def mostrar_inventario(conexion):
    '''
    Muestra todas las herramientas con su stock actual.
    Si el inventario está vacío, lo informa con un mensaje.
    '''
    inventario = listar_herramientas(conexion)
    if len(inventario) == 0:
        print('Todavía no hay herramientas cargadas.')
        return

    print('--- Inventario ---')
    for producto in inventario:
        print(f"{producto['herramienta']}: {producto['cantidad']} unidades")
    input("Presione Enter para volver al menu!")


def reporte_agotados(conexion):
    '''
    Muestra las herramientas cuyo stock es igual a 0.
    Distingue entre inventario vacío y ninguna herramienta agotada.
    '''
    inventario = listar_herramientas(conexion)
    if len(inventario) == 0:
        print('Todavía no hay herramientas cargadas.')
        return

    hay_agotados = False
    print('--- Herramientas agotadas ---')
    for producto in inventario:
        if producto['cantidad'] == 0:
            print(producto['herramienta'])
            hay_agotados = True

    if not hay_agotados:
        print('Ninguna herramienta tiene stock cero.')
    input("Presione Enter para volver al menu!")


def consultar_stock(conexion):
    '''
    Busca una herramienta por nombre y muestra su stock.
    Si el nombre está vacío, el ValueError sube hasta main().
    '''
    if len(listar_herramientas(conexion)) == 0:
        print('Todavía no hay herramientas cargadas.')
        return

    nombre = input('Nombre de la herramienta a consultar: ')
    validar_nombre(nombre)

    producto = buscar_herramienta(conexion, nombre)
    if producto is None:
        print('Esa herramienta no se encuentra en el catálogo.')
    else:
        print(f"Stock de {producto['herramienta']}: {producto['cantidad']} unidades")
        input("Presione una tecla para contiluar...")


def gestionar_producto(conexion):
    '''
    Da de alta una herramienta nueva o actualiza el stock de una existente.
    '''
    nombre = input('Nombre de la herramienta: ').strip()
    validar_nombre(nombre)

    producto = buscar_herramienta(conexion, nombre)
    if producto is None:
        print('Esa herramienta no existe en el inventario.')
        if not confirmar('¿Desea darla de alta?'):
            print('No se realizaron cambios.')
            input("Presione Enter para volver al menu!")
            return

        stock = convertir_entero(
            input('Stock inicial: '),
            'El stock debe ser un número entero, sin letras ni decimales.'
        )
        validar_stock(stock)
        agregar_herramienta(conexion, nombre, stock)
        print(f'Producto "{nombre}" agregado con {stock} unidades.')
        input("Presione Enter para volver al menu!")
        return

    print(f"Stock actual de {producto['herramienta']}: {producto['cantidad']} unidades")
    if not confirmar('¿Desea actualizar el stock?'):
        print('No se realizaron cambios.')
        input("Presione Enter para volver al menu!")
        return

    print('Tipo de movimiento: 1. Venta  2. Ingreso')
    tipo = input('Elija el tipo: ').strip().lower()
    if tipo != '1' and tipo != 'venta' and tipo != '2' and tipo != 'ingreso':
        print('Tipo de movimiento inválido. Debe ser venta o ingreso.')
        input("Presione Enter para volver al menu!")
        return

    unidades = convertir_entero(input('Cantidad de unidades: '), 'Las unidades deben ser un número entero, sin letras ni decimales.')
    validar_entero_positivo(unidades, 'Las unidades')

    if tipo == '1' or tipo == 'venta':
        if unidades > producto['cantidad']:
            raise ValueError('No hay stock suficiente para esa venta.')
        cantidad_actual = actualizar_stock(conexion, producto['id'], -unidades)
        print(f"Venta registrada. Stock de {producto['herramienta']}: {cantidad_actual}")
        input("Presione Enter para volver al menu!")
    else:
        cantidad_actual = actualizar_stock(conexion, producto['id'], unidades)
        print(f"Ingreso registrado. Stock de {producto['herramienta']}: {cantidad_actual}")
        input("Presione Enter para volver al menu!")


def confirmar(mensaje):
    '''
    Solicita una respuesta afirmativa o negativa.
    '''
    while True:
        respuesta = input(f'{mensaje} (s/n): ').strip().casefold()
        if respuesta in ('s', 'si', 'sí'):
            return True
        if respuesta in ('n', 'no'):
            return False
        print('Respuesta inválida. Ingrese s o n.')


def cargar_herramientas(conexion):
    '''
    Carga varias herramientas con su stock inicial.
    Los errores se capturan acá mismo y se vuelve a pedir solo el dato inválido.
    Una herramienta se agrega recién cuando nombre y stock son válidos.
    '''
    # 1. Cuántas herramientas se van a cargar
    cantidad_valida = False
    while not cantidad_valida:
        try:
            texto = input('¿Cuántas herramientas distintas va a cargar? ')
            cantidad = convertir_entero(texto, 'La cantidad debe ser un número entero, sin letras ni decimales.')
            validar_entero_positivo(cantidad, 'La cantidad de herramientas')
            cantidad_valida = True
        except ValueError as e:
            print(f'Error: {e}')

    # 2. Una vuelta por cada herramienta
    for i in range(cantidad):
        print(f'--- Herramienta {i + 1} de {cantidad} ---')

        # 2a. Nombre: reintenta solo el nombre
        nombre_valido = False
        while not nombre_valido:
            try:
                nombre = input('Nombre: ').strip()
                validar_nombre_nuevo(
                    nombre,
                    buscar_herramienta(conexion, nombre) is not None
                )
                nombre_valido = True
            except ValueError as e:
                print(f'Error: {e}')

        # 2b. Stock: reintenta solo el stock, el nombre se conserva
        stock_valido = False
        while not stock_valido:
            try:
                texto = input('Stock inicial: ')
                stock = convertir_entero(texto, 'El stock debe ser un número entero, sin letras ni decimales.')
                validar_stock(stock)
                stock_valido = True
            except ValueError as e:
                print(f'Error: {e}')

        # 2c. Recién ahora se agrega
        agregar_herramienta(conexion, nombre, stock)
        print(f'Herramienta "{nombre}" cargada con {stock} unidades.')
