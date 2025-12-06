#!/usr/bin/env python3
"""
Script para añadir columnas faltantes a las tablas en Supabase.
"""

import os
from pathlib import Path
from dotenv import load_dotenv
import subprocess

# Cargar variables de entorno
env_path = Path(__file__).parent.parent / ".env"
load_dotenv(env_path)

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_SERVICE_KEY = os.getenv("SUPABASE_SERVICE_KEY")

if not SUPABASE_URL or not SUPABASE_SERVICE_KEY:
    print("❌ Error: SUPABASE_URL o SUPABASE_SERVICE_KEY no encontrados")
    exit(1)

# Extraer información de la URL de Supabase
# URL format: https://PROJECT_ID.supabase.co
project_id = SUPABASE_URL.split("//")[1].split(".")[0]

print(f"🔧 Proyecto Supabase: {project_id}")
print(f"📊 Base de datos: {SUPABASE_URL}")
print("\n" + "="*80)
print("SQL PARA EJECUTAR EN SUPABASE CONSOLE:")
print("="*80 + "\n")

# Queries SQL para agregar columnas
sql_queries = [
    # Verificar y agregar columnas a clientes
    """
    -- Agregar columnas faltantes a tabla clientes
    ALTER TABLE clientes
    ADD COLUMN IF NOT EXISTS ciudad TEXT,
    ADD COLUMN IF NOT EXISTS estado TEXT DEFAULT 'Activo',
    ADD COLUMN IF NOT EXISTS fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ADD COLUMN IF NOT EXISTS updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP;
    """,
    
    # Agregar índices para mejorar rendimiento
    """
    -- Crear índices para mejorar rendimiento
    CREATE INDEX IF NOT EXISTS idx_clientes_email ON clientes(email);
    CREATE INDEX IF NOT EXISTS idx_productos_categoria ON productos(categoria);
    CREATE INDEX IF NOT EXISTS idx_inventario_producto ON inventario(producto_id);
    CREATE INDEX IF NOT EXISTS idx_ventas_fecha ON hechos_partidas_venta(fecha);
    """,
]

for i, query in enumerate(sql_queries, 1):
    print(f"-- Query {i}:\n")
    print(query)
    print()

print("="*80)
print("\n✅ Copia el SQL anterior y ejecuta en:")
print("   1. Accede a https://app.supabase.com")
print("   2. Selecciona tu proyecto")
print("   3. Ve a SQL Editor")
print("   4. Pega el SQL anterior")
print("   5. Haz clic en 'Run'")
print("\n📌 Una vez que ejecutes el SQL, el dashboard funcionará correctamente.")
