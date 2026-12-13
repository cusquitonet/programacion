'''
Funciones auxiliares para el TPI
Colocamos estas funciones por separado ya que el mismo codigo se repetia en varias partes del programa, asi generamos menos codigo y
se mantiene lo mas limpio posible el codigo.
'''

def validar_nombre(nombre):
    '''
    Valida que el nombre de una herramienta no esté vacío.
    '''
    if nombre.strip() == "":
        raise ValueError("El nombre de la herramienta no puede estar vacío.")


def validar_nombre_nuevo(nombre, ya_existe):
    '''
    Valida que el nombre de la herramienta no esté vacío ni exista en la base de datos.
    '''
    validar_nombre(nombre)
    if ya_existe:
        raise ValueError("La herramienta ya existe!")


def validar_opcion(opcion):
    '''
    Valida que la opcion del menu este dentro del rango requerido.
    '''
    if opcion < 1 or opcion > 6:
        raise ValueError('Opción fuera de rango (1 a 6).')


def validar_stock(stock):
    '''
    Valida que no ingrese un numero negativo.
    '''
    if stock < 0:
        raise ValueError('El stock no puede ser negativo.')


def validar_entero_positivo(valor, descripcion):
    '''
    Valida que un número entero sea mayor que 0.
    El parámetro descripcion se usa para armar un mensaje claro.
    '''
    if valor <= 0:
        raise ValueError(f'{descripcion} debe ser mayor que 0.')


def convertir_entero(texto, mensaje):
    '''
    Convierte un texto a número entero.
    Si no se puede convertir, lanza ValueError con el mensaje indicado.
    '''
    try:
        return int(texto)
    except ValueError:
        raise ValueError(mensaje)