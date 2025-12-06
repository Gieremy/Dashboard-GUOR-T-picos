"""
Módulo para gestionar datos en SQLite local
"""
import sqlite3
import pandas as pd
from datetime import datetime
from pathlib import Path

# Crear carpeta de datos si no existe
DATA_DIR = Path(__file__).parent.parent / "data"
DATA_DIR.mkdir(exist_ok=True)

DB_PATH = DATA_DIR / "dashboard.db"

def get_connection():
    """Obtiene conexión a la base de datos SQLite"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_database():
    """Inicializa las tablas en SQLite"""
    conn = get_connection()
    cursor = conn.cursor()
    
    # Crear tabla de clientes
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            telefono TEXT,
            ciudad TEXT,
            estado TEXT DEFAULT 'Activo',
            fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Crear tabla de productos
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            precio_venta DECIMAL(10, 2) NOT NULL,
            costo_unitario DECIMAL(10, 2),
            margen_bruto DECIMAL(5, 4),
            categoria TEXT,
            talla TEXT,
            color TEXT,
            fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Crear tabla de inventario
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS inventario (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            producto_id INTEGER NOT NULL REFERENCES productos(id) ON DELETE CASCADE,
            producto_nombre TEXT NOT NULL,
            stock_actual INTEGER DEFAULT 0,
            stock_minimo INTEGER DEFAULT 10,
            umbral_reord INTEGER DEFAULT 20,
            ubicacion TEXT,
            fecha_actualizacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Crear tabla de ventas
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS hechos_partidas_venta (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fecha DATE NOT NULL,
            producto_id INTEGER NOT NULL REFERENCES productos(id) ON DELETE CASCADE,
            producto_nombre TEXT NOT NULL,
            cantidad INTEGER NOT NULL,
            precio_unitario DECIMAL(10, 2) NOT NULL,
            monto_venta DECIMAL(10, 2) NOT NULL,
            cliente_id INTEGER NOT NULL REFERENCES clientes(id) ON DELETE CASCADE,
            cliente_nombre TEXT NOT NULL,
            fecha_venta TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    conn.commit()
    conn.close()

# ==================== CLIENTES ====================
def get_clientes():
    """Obtiene todos los clientes"""
    try:
        conn = get_connection()
        df = pd.read_sql_query("SELECT * FROM clientes ORDER BY id DESC", conn)
        conn.close()
        return df
    except Exception as e:
        print(f"Error al obtener clientes: {e}")
        return pd.DataFrame()

def insert_cliente(nombre, email, telefono, ciudad, estado):
    """Inserta un nuevo cliente"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO clientes (nombre, email, telefono, ciudad, estado) VALUES (?, ?, ?, ?, ?)",
            (nombre, email, telefono, ciudad, estado)
        )
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        raise Exception(f"Error al insertar cliente: {e}")

# ==================== PRODUCTOS ====================
def get_productos():
    """Obtiene todos los productos"""
    try:
        conn = get_connection()
        df = pd.read_sql_query("SELECT * FROM productos ORDER BY id DESC", conn)
        conn.close()
        return df
    except Exception as e:
        print(f"Error al obtener productos: {e}")
        return pd.DataFrame()

def insert_producto(nombre, descripcion, precio_venta, costo_unitario, categoria, talla, color):
    """Inserta un nuevo producto"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        margen_bruto = (precio_venta - costo_unitario) / precio_venta if precio_venta > 0 else 0
        
        cursor.execute(
            """INSERT INTO productos (nombre, descripcion, precio_venta, costo_unitario, margen_bruto, categoria, talla, color)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
            (nombre, descripcion, float(precio_venta), float(costo_unitario), float(margen_bruto), categoria, talla, color)
        )
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        raise Exception(f"Error al insertar producto: {e}")

# ==================== INVENTARIO ====================
def get_inventario():
    """Obtiene todos los registros de inventario"""
    try:
        conn = get_connection()
        df = pd.read_sql_query("SELECT * FROM inventario ORDER BY id DESC", conn)
        conn.close()
        return df
    except Exception as e:
        print(f"Error al obtener inventario: {e}")
        return pd.DataFrame()

def insert_inventario(producto_id, producto_nombre, stock_actual, stock_minimo, umbral_reord, ubicacion):
    """Inserta un nuevo registro de inventario"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """INSERT INTO inventario (producto_id, producto_nombre, stock_actual, stock_minimo, umbral_reord, ubicacion)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (int(producto_id), producto_nombre, int(stock_actual), int(stock_minimo), int(umbral_reord), ubicacion)
        )
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        raise Exception(f"Error al insertar inventario: {e}")

def update_inventario_stock(id, nuevo_stock):
    """Actualiza el stock de un producto"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE inventario SET stock_actual = ? WHERE id = ?", (int(nuevo_stock), id))
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        raise Exception(f"Error al actualizar inventario: {e}")

# ==================== VENTAS ====================
def get_ventas():
    """Obtiene todos los registros de ventas"""
    try:
        conn = get_connection()
        df = pd.read_sql_query("SELECT * FROM hechos_partidas_venta ORDER BY id DESC", conn)
        conn.close()
        return df
    except Exception as e:
        print(f"Error al obtener ventas: {e}")
        return pd.DataFrame()

def insert_venta(fecha, producto_id, producto_nombre, cantidad, precio_unitario, cliente_id, cliente_nombre):
    """Inserta una nueva venta"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        monto_venta = float(cantidad) * float(precio_unitario)
        
        cursor.execute(
            """INSERT INTO hechos_partidas_venta (fecha, producto_id, producto_nombre, cantidad, precio_unitario, monto_venta, cliente_id, cliente_nombre)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
            (fecha, int(producto_id), producto_nombre, int(cantidad), float(precio_unitario), float(monto_venta), int(cliente_id), cliente_nombre)
        )
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        raise Exception(f"Error al insertar venta: {e}")

# Inicializar base de datos al importar
init_database()
