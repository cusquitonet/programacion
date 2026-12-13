from logica_negocio import mostrar_inventario
from logica_negocio import reporte_agotados
from logica_negocio import consultar_stock
from logica_negocio import gestionar_producto
from logica_negocio import cargar_herramientas
from funciones_auxiliares import validar_opcion 
from funciones_auxiliares import convertir_entero
from base_datos import inicializar_base_datos

def mostrar_menu():
    '''
    Muestra el texto del menú principal con las seis opciones.
    '''
    print('===== CONTROL DE INVENTARIO =====')
    print('1. Cargar herramientas')
    print('2. Mostrar inventario')
    print('3. Consultar stock')
    print('4. Reporte de agotados')
    print('5. Alta / actualización de producto')
    print('6. Salir')


def main():
    '''
    Abre la base de datos y mantiene el menú activo hasta que se elige la opción 6.
    Es el único lugar que captura los errores que salen de las opciones 3 y 5.
    '''
    conexion = inicializar_base_datos()
    opcion = 0

    try:
        while opcion != 6:
            mostrar_menu()
            try:
                texto = input('Seleccione una opción: ')
                opcion = convertir_entero(texto, 'La opción debe ser un número entero.')
                validar_opcion(opcion)

                if opcion == 1:
                    cargar_herramientas(conexion)
                elif opcion == 2:
                    mostrar_inventario(conexion)
                elif opcion == 3:
                    consultar_stock(conexion)
                elif opcion == 4:
                    reporte_agotados(conexion)
                elif opcion == 5:
                    gestionar_producto(conexion)
            except ValueError as e:
                print(f'Error: {e}')
    finally:
        conexion.close()
    
    print('Programa finalizado. ¡Hasta luego!')


if __name__ == '__main__':
    main()