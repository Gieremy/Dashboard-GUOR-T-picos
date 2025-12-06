# dashboard/utils/supabase_integration.py
import os
from pathlib import Path
from dotenv import load_dotenv
from supabase import create_client
import pandas as pd
from datetime import datetime

# Cargar variables de entorno
env_path = Path(__file__).parent.parent.parent / ".env"
load_dotenv(env_path)

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_SERVICE_KEY = os.getenv("SUPABASE_SERVICE_KEY")

def get_supabase_client():
    """Obtiene el cliente de Supabase."""
    if not SUPABASE_URL or not SUPABASE_SERVICE_KEY:
        raise ValueError("SUPABASE_URL o SUPABASE_SERVICE_KEY no están configurados")
    
    return create_client(SUPABASE_URL, SUPABASE_SERVICE_KEY)

def init_supabase_tables():
    """Inicializa las tablas en Supabase si no existen."""
    try:
        client = get_supabase_client()
        
        # Las tablas ya deben existir en Supabase
        # Solo verificamos que podamos conectar
        response = client.table('clientes').select('*').limit(1).execute()
        return True
    except Exception as e:
        print(f"Nota: {e}")
        return False

# ==================== CLIENTES ====================
def get_clientes():
    """Obtiene todos los clientes."""
    try:
        client = get_supabase_client()
        response = client.table('clientes').select('*').execute()
        return pd.DataFrame(response.data) if response.data else pd.DataFrame()
    except Exception as e:
        print(f"Error al obtener clientes: {e}")
        return pd.DataFrame()

def insert_cliente(nombre, email, telefono, ciudad, estado):
    """Inserta un nuevo cliente."""
    try:
        client = get_supabase_client()
        data = {
            'nombre': nombre,
            'email': email,
            'telefono': telefono,
            'ciudad': ciudad,
            'estado': estado,
            'fecha_registro': datetime.now().isoformat()
        }
        response = client.table('clientes').insert([data]).execute()
        return response.data[0] if response.data else None
    except Exception as e:
        raise Exception(f"Error al insertar cliente: {e}")

# ==================== PRODUCTOS ====================
def get_productos():
    """Obtiene todos los productos."""
    try:
        client = get_supabase_client()
        response = client.table('productos').select('*').execute()
        return pd.DataFrame(response.data) if response.data else pd.DataFrame()
    except Exception as e:
        print(f"Error al obtener productos: {e}")
        return pd.DataFrame()

def insert_producto(nombre, descripcion, precio_venta, costo_unitario, categoria, talla, color):
    """Inserta un nuevo producto."""
    try:
        client = get_supabase_client()
        margen_bruto = (precio_venta - costo_unitario) / precio_venta if precio_venta > 0 else 0
        
        data = {
            'nombre': nombre,
            'descripcion': descripcion,
            'precio_venta': float(precio_venta),
            'costo_unitario': float(costo_unitario),
            'margen_bruto': float(margen_bruto),
            'categoria': categoria,
            'talla': talla,
            'color': color
        }
        response = client.table('productos').insert([data]).execute()
        return response.data[0] if response.data else None
    except Exception as e:
        raise Exception(f"Error al insertar producto: {e}")

# ==================== INVENTARIO ====================
def get_inventario():
    """Obtiene todos los registros de inventario."""
    try:
        client = get_supabase_client()
        response = client.table('inventario').select('*').execute()
        return pd.DataFrame(response.data) if response.data else pd.DataFrame()
    except Exception as e:
        print(f"Error al obtener inventario: {e}")
        return pd.DataFrame()

def insert_inventario(producto_id, producto_nombre, stock_actual, stock_minimo, umbral_reord, ubicacion):
    """Inserta un nuevo registro de inventario."""
    try:
        client = get_supabase_client()
        data = {
            'producto_id': int(producto_id),
            'producto_nombre': producto_nombre,
            'stock_actual': int(stock_actual),
            'stock_minimo': int(stock_minimo),
            'umbral_reord': int(umbral_reord),
            'ubicacion': ubicacion
        }
        response = client.table('inventario').insert([data]).execute()
        return response.data[0] if response.data else None
    except Exception as e:
        raise Exception(f"Error al insertar inventario: {e}")

def update_inventario_stock(id, nuevo_stock):
    """Actualiza el stock de un producto."""
    try:
        client = get_supabase_client()
        data = {'stock_actual': int(nuevo_stock)}
        response = client.table('inventario').update(data).eq('id', id).execute()
        return response.data[0] if response.data else None
    except Exception as e:
        raise Exception(f"Error al actualizar inventario: {e}")

# ==================== VENTAS ====================
def get_ventas():
    """Obtiene todos los registros de ventas."""
    try:
        client = get_supabase_client()
        response = client.table('hechos_partidas_venta').select('*').execute()
        return pd.DataFrame(response.data) if response.data else pd.DataFrame()
    except Exception as e:
        print(f"Error al obtener ventas: {e}")
        return pd.DataFrame()

def insert_venta(fecha, producto_id, producto_nombre, cantidad, precio_unitario, cliente_id, cliente_nombre):
    """Inserta una nueva venta."""
    try:
        client = get_supabase_client()
        monto_venta = float(cantidad) * float(precio_unitario)
        
        data = {
            'fecha': fecha,
            'producto_id': int(producto_id),
            'producto_nombre': producto_nombre,
            'cantidad': int(cantidad),
            'precio_unitario': float(precio_unitario),
            'monto_venta': float(monto_venta),
            'cliente_id': int(cliente_id),
            'cliente_nombre': cliente_nombre
        }
        response = client.table('hechos_partidas_venta').insert([data]).execute()
        return response.data[0] if response.data else None
    except Exception as e:
        raise Exception(f"Error al insertar venta: {e}")
