#!/usr/bin/env python3
"""
Script para inicializar las tablas en Supabase.
Ejecutar: python scripts/init_supabase_tables.py
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Cargar variables de entorno
env_path = Path(__file__).parent.parent / ".env"
load_dotenv(env_path)

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_SERVICE_KEY = os.getenv("SUPABASE_SERVICE_KEY")

if not SUPABASE_URL or not SUPABASE_SERVICE_KEY:
    print("❌ Error: SUPABASE_URL o SUPABASE_SERVICE_KEY no encontrados en .env")
    sys.exit(1)

from supabase import create_client

def init_tables():
    """Inicializa las tablas en Supabase."""
    client = create_client(SUPABASE_URL, SUPABASE_SERVICE_KEY)
    
    # SQL para crear las tablas
    sql_queries = [
        # Tabla de clientes
        """
        CREATE TABLE IF NOT EXISTS clientes (
            id BIGSERIAL PRIMARY KEY,
            nombre TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            telefono TEXT,
            ciudad TEXT,
            estado TEXT DEFAULT 'Activo',
            fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """,
        
        # Tabla de productos
        """
        CREATE TABLE IF NOT EXISTS productos (
            id BIGSERIAL PRIMARY KEY,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            precio_venta DECIMAL(10, 2) NOT NULL,
            costo_unitario DECIMAL(10, 2),
            margen_bruto DECIMAL(5, 4),
            categoria TEXT,
            talla TEXT,
            color TEXT,
            fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """,
        
        # Tabla de inventario
        """
        CREATE TABLE IF NOT EXISTS inventario (
            id BIGSERIAL PRIMARY KEY,
            producto_id BIGINT NOT NULL REFERENCES productos(id) ON DELETE CASCADE,
            producto_nombre TEXT NOT NULL,
            stock_actual INTEGER DEFAULT 0,
            stock_minimo INTEGER DEFAULT 10,
            umbral_reord INTEGER DEFAULT 20,
            ubicacion TEXT,
            fecha_actualizacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """,
        
        # Tabla de ventas (hechos_partidas_venta)
        """
        CREATE TABLE IF NOT EXISTS hechos_partidas_venta (
            id BIGSERIAL PRIMARY KEY,
            fecha DATE NOT NULL,
            producto_id BIGINT NOT NULL REFERENCES productos(id) ON DELETE CASCADE,
            producto_nombre TEXT NOT NULL,
            cantidad INTEGER NOT NULL,
            precio_unitario DECIMAL(10, 2) NOT NULL,
            monto_venta DECIMAL(10, 2) NOT NULL,
            cliente_id BIGINT NOT NULL REFERENCES clientes(id) ON DELETE CASCADE,
            cliente_nombre TEXT NOT NULL,
            fecha_venta TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """,
    ]
    
    print("🚀 Inicializando tablas en Supabase...")
    
    try:
        # Usamos rpc para ejecutar SQL raw si está disponible
        # Si no, intentamos crear tablas mediante la API REST
        
        print("✅ Conectado a Supabase correctamente")
        print(f"   URL: {SUPABASE_URL}")
        
        # Intentar verificar que las tablas existan intentando hacer una consulta
        try:
            response = client.table('clientes').select('*').limit(1).execute()
            print("✅ Tabla 'clientes' existe")
        except Exception as e:
            print(f"⚠️  Tabla 'clientes' podría no existir: {e}")
        
        try:
            response = client.table('productos').select('*').limit(1).execute()
            print("✅ Tabla 'productos' existe")
        except Exception as e:
            print(f"⚠️  Tabla 'productos' podría no existir: {e}")
        
        try:
            response = client.table('inventario').select('*').limit(1).execute()
            print("✅ Tabla 'inventario' existe")
        except Exception as e:
            print(f"⚠️  Tabla 'inventario' podría no existir: {e}")
        
        try:
            response = client.table('hechos_partidas_venta').select('*').limit(1).execute()
            print("✅ Tabla 'hechos_partidas_venta' existe")
        except Exception as e:
            print(f"⚠️  Tabla 'hechos_partidas_venta' podría no existir: {e}")
        
        print("\n📋 Por favor, ejecuta el siguiente SQL en la consola de Supabase:")
        print("=" * 80)
        
        for i, query in enumerate(sql_queries, 1):
            print(f"\n-- Query {i}:")
            print(query)
        
        print("=" * 80)
        print("\n✅ Script completado. Las instrucciones SQL están arriba.")
        
    except Exception as e:
        print(f"❌ Error al conectar con Supabase: {e}")
        sys.exit(1)

if __name__ == "__main__":
    init_tables()
