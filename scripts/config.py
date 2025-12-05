import os
from dotenv import load_dotenv

load_dotenv()

# --- CONFIGURACIÓN DE AIRTABLE ---

# 1. Tu clave de API/Token de Airtable (Debes obtenerlo de la web de Airtable)
AIRTABLE_API_KEY = os.getenv("AIRTABLE_API_KEY")

# 2. Base ID de la URL que proporcionaste
AIRTABLE_BASE_ID = os.getenv("AIRTABLE_BASE_ID")

# 3. Nombres exactos de tus 5 tablas en Airtable
AIRTABLE_TABLE_CLIENTES = "Contactos y Clientes" 
AIRTABLE_TABLE_PRODUCTOS = "Gestión de Productos y Diseño"
AIRTABLE_TABLE_INVENTARIO = "Inventario y Materiales" 
AIRTABLE_TABLE_PEDIDOS = "Órdenes de Pedido y Ventas" 
AIRTABLE_TABLE_PARTIDAS = "Partidas de Pedido"

# --- CONFIGURACIÓN DE SUPABASE (DB_CONFIG) ---
DB_HOST = os.environ.get("DB_HOST") 
DB_PORT = os.environ.get("DB_PORT")
DB_NAME = os.environ.get("DB_NAME")
DB_USER = os.environ.get("DB_USER") 
DB_PASSWORD = os.environ.get("DB_PASSWORD")

# DICCIONARIO DE CONEXIÓN REQUERIDO POR psycopg2 EN load.py
DB_CONFIG = {
    "host": DB_HOST,
    "port": DB_PORT,
    "dbname": DB_NAME,
    "user": DB_USER,
    "password": DB_PASSWORD
}