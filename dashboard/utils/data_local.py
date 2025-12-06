# dashboard/utils/data_local.py
import pandas as pd
import numpy as np
from pathlib import Path
import sqlite3
from datetime import datetime, timedelta

# Ruta de la base de datos local
DB_PATH = Path(__file__).parent.parent.parent / "data" / "dashboard.db"
DB_PATH.parent.mkdir(exist_ok=True)

def init_database():
    """Inicializa la base de datos local con tablas."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Tabla de ventas
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS hechos_partidas_venta (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fecha DATE,
            producto_id INTEGER,
            producto_nombre TEXT,
            cantidad INTEGER,
            precio_unitario REAL,
            monto_venta REAL,
            cliente_id INTEGER,
            cliente_nombre TEXT
        )
    ''')
    
    # Tabla de inventario
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS inventario (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            producto_id INTEGER,
            producto_nombre TEXT,
            stock_actual INTEGER,
            stock_minimo INTEGER,
            umbral_reord INTEGER,
            ubicacion TEXT
        )
    ''')
    
    # Tabla de clientes
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            email TEXT,
            telefono TEXT,
            ciudad TEXT,
            estado TEXT,
            fecha_registro DATE
        )
    ''')
    
    # Tabla de productos
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            descripcion TEXT,
            precio_venta REAL,
            costo_unitario REAL,
            margen_bruto REAL,
            categoria TEXT,
            talla TEXT,
            color TEXT
        )
    ''')
    
    conn.commit()
    conn.close()

def generate_sample_data():
    """Genera datos de muestra si las tablas están vacías."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Verificar si hay datos en la tabla de ventas
    cursor.execute('SELECT COUNT(*) FROM hechos_partidas_venta')
    if cursor.fetchone()[0] > 0:
        conn.close()
        return  # Ya hay datos
    
    # Generar clientes
    clientes = pd.DataFrame({
        'nombre': ['Juan García', 'María López', 'Carlos Rodríguez', 'Ana Martínez', 'Pedro Sánchez'],
        'email': ['juan@email.com', 'maria@email.com', 'carlos@email.com', 'ana@email.com', 'pedro@email.com'],
        'telefono': ['555-0001', '555-0002', '555-0003', '555-0004', '555-0005'],
        'ciudad': ['Bogotá', 'Medellín', 'Cali', 'Barranquilla', 'Bogotá'],
        'estado': ['Activo', 'Activo', 'Activo', 'Activo', 'Activo'],
        'fecha_registro': [datetime.now() - timedelta(days=i*30) for i in range(5)]
    })
    
    # Generar productos
    productos = pd.DataFrame({
        'nombre': ['Blusa Elegante', 'Pantalón Casual', 'Vestido Formal', 'Chaqueta de Cuero', 'Camiseta Básica'],
        'descripcion': ['Blusa de seda para mujer', 'Pantalón de algodón', 'Vestido de noche', 'Chaqueta de cuero genuino', 'Camiseta de algodón 100%'],
        'precio_venta': [89.99, 65.99, 129.99, 199.99, 24.99],
        'costo_unitario': [45.00, 32.00, 65.00, 100.00, 12.00],
        'margen_bruto': [0.50, 0.52, 0.50, 0.50, 0.52],
        'categoria': ['Blusas', 'Pantalones', 'Vestidos', 'Chaquetas', 'Camisetas'],
        'talla': ['M', 'M', 'S', 'L', 'M'],
        'color': ['Rosa', 'Negro', 'Azul', 'Negro', 'Blanco']
    })
    
    # Generar inventario
    inventario = pd.DataFrame({
        'producto_id': range(1, 6),
        'producto_nombre': productos['nombre'],
        'stock_actual': [45, 23, 12, 8, 100],
        'stock_minimo': [10, 10, 5, 5, 20],
        'umbral_reord': [20, 20, 10, 10, 50],
        'ubicacion': ['Estante A1', 'Estante B2', 'Estante C1', 'Almacén', 'Estante A2']
    })
    
    # Generar ventas (últimos 30 días)
    ventas = []
    for i in range(50):
        fecha = datetime.now() - timedelta(days=np.random.randint(0, 30))
        producto_id = np.random.randint(1, 6)
        cliente_id = np.random.randint(1, 6)
        cantidad = np.random.randint(1, 5)
        precio = productos.iloc[producto_id-1]['precio_venta']
        
        ventas.append({
            'fecha': fecha.date(),
            'producto_id': producto_id,
            'producto_nombre': productos.iloc[producto_id-1]['nombre'],
            'cantidad': cantidad,
            'precio_unitario': precio,
            'monto_venta': precio * cantidad,
            'cliente_id': cliente_id,
            'cliente_nombre': clientes.iloc[cliente_id-1]['nombre']
        })
    
    df_ventas = pd.DataFrame(ventas)
    
    # Insertar datos en la BD
    clientes.to_sql('clientes', conn, if_exists='replace', index=False)
    productos.to_sql('productos', conn, if_exists='replace', index=False)
    inventario.to_sql('inventario', conn, if_exists='replace', index=False)
    df_ventas.to_sql('hechos_partidas_venta', conn, if_exists='replace', index=False)
    
    conn.commit()
    conn.close()

def get_ventas_data():
    """Obtiene los datos de ventas."""
    init_database()
    generate_sample_data()
    
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query('SELECT * FROM hechos_partidas_venta', conn)
    conn.close()
    return df

def get_inventario_data():
    """Obtiene los datos de inventario."""
    init_database()
    generate_sample_data()
    
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query('SELECT * FROM inventario', conn)
    conn.close()
    return df

def get_clientes_data():
    """Obtiene los datos de clientes."""
    init_database()
    generate_sample_data()
    
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query('SELECT * FROM clientes', conn)
    conn.close()
    return df

def get_productos_data():
    """Obtiene los datos de productos."""
    init_database()
    generate_sample_data()
    
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query('SELECT * FROM productos', conn)
    conn.close()
    return df

def save_venta(fecha, producto_id, producto_nombre, cantidad, precio_unitario, monto_venta, cliente_id, cliente_nombre):
    """Guarda una nueva venta."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO hechos_partidas_venta 
        (fecha, producto_id, producto_nombre, cantidad, precio_unitario, monto_venta, cliente_id, cliente_nombre)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', (fecha, producto_id, producto_nombre, cantidad, precio_unitario, monto_venta, cliente_id, cliente_nombre))
    conn.commit()
    conn.close()
