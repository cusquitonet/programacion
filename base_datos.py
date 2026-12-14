import sqlite3
from pathlib import Path


RUTA_BASE_DATOS = Path(__file__).with_name('inventario.db')


def inicializar_base_datos(ruta=RUTA_BASE_DATOS):
    '''
    Abre la base de datos y crea la tabla de herramientas si todavía no existe.
    '''
    conexion = sqlite3.connect(ruta)
    conexion.row_factory = sqlite3.Row
    conexion.execute('''
        CREATE TABLE IF NOT EXISTS herramientas (
            id INTEGER PRIMARY KEY,
            herramienta TEXT NOT NULL,
            herramienta_normalizada TEXT NOT NULL UNIQUE,
            cantidad INTEGER NOT NULL CHECK (cantidad >= 0)
        )
    ''')
    conexion.commit()
    return conexion


def listar_herramientas(conexion):
    '''
    Devuelve todas las herramientas ordenadas por su identificador.
    '''
    filas = conexion.execute(
        'SELECT id, herramienta, cantidad FROM herramientas ORDER BY id'
    ).fetchall()
    return [dict(fila) for fila in filas]


def buscar_herramienta(conexion, nombre):
    '''
    Busca una herramienta por nombre, sin distinguir mayúsculas ni espacios externos.
    '''
    fila = conexion.execute(
        '''SELECT id, herramienta, cantidad FROM herramientas
           WHERE herramienta_normalizada = ?''',
        (nombre.strip().casefold(),)
    ).fetchone()
    return dict(fila) if fila is not None else None


def agregar_herramienta(conexion, nombre, cantidad):
    '''
    Guarda una herramienta y evita nombres duplicados.
    '''
    try:
        conexion.execute(
            '''INSERT INTO herramientas
               (herramienta, herramienta_normalizada, cantidad)
               VALUES (?, ?, ?)''',
            (nombre, nombre.strip().casefold(), cantidad)
        )
        conexion.commit()
    except sqlite3.IntegrityError as error:
        if 'herramienta_normalizada' in str(error):
            raise ValueError('La herramienta ya existe!') from None
        raise


def actualizar_stock(conexion, id_herramienta, variacion):
    '''
    Actualiza el stock sin permitir que quede por debajo de cero.
    '''
    cursor = conexion.execute(
        '''UPDATE herramientas
           SET cantidad = cantidad + ?
           WHERE id = ? AND cantidad + ? >= 0''',
        (variacion, id_herramienta, variacion)
    )
    if cursor.rowcount == 0:
        raise ValueError('No hay stock suficiente para esa venta.')
    conexion.commit()
    return conexion.execute(
        'SELECT cantidad FROM herramientas WHERE id = ?',
        (id_herramienta,)
    ).fetchone()['cantidad']
