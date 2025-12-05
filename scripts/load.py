# scripts/load.py
import psycopg2
import pandas as pd
from io import StringIO
from scripts.config import DB_CONFIG

def load_data_frame(df: pd.DataFrame, table_name: str, if_exists: str = 'replace'):
    """
    Carga un DataFrame en una tabla de PostgreSQL de forma eficiente (copy_from).
    
    Args:
        df: DataFrame de Pandas a cargar.
        table_name: Nombre de la tabla en Supabase.
        if_exists: 'replace' para truncar la tabla, 'append' para añadir registros.
    """
    if df.empty:
        print(f"⚠️ El DataFrame para la tabla '{table_name}' está vacío. No se realiza la carga.")
        return

    conn = None
    try:
        # 1. Conexión a la base de datos
        conn = psycopg2.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        # 2. Preparar la tabla (Truncate/Replace)
        if if_exists == 'replace':
            print(f"Truncando la tabla '{table_name}' antes de la carga...")
            # TRUNCATE TABLE ... CASCADE es crucial para limpiar datos
            # y reiniciar la identidad (si la tienes) sin fallar por FKs.
            cursor.execute(f"TRUNCATE TABLE {table_name} RESTART IDENTITY CASCADE;")
        
        # 3. Preparar los datos para copy_from (método más rápido)
        buffer = StringIO()
        # Exportar a CSV con separador de tabulación y valores nulos como '\N'
        df.to_csv(buffer, index=False, header=False, sep='\t', na_rep='\\N')
        buffer.seek(0)
        
        # 4. Ejecutar COPY
        columns = ', '.join(df.columns)
        print(f"Cargando {len(df)} registros en '{table_name}' (Columnas: {columns})...")
        
        cursor.copy_from(
            file=buffer,
            table=table_name,
            sep='\t',
            columns=df.columns
        )
        
        conn.commit()
        print(f"✅ Carga de {table_name} exitosa.")

    except psycopg2.Error as e:
        print(f"❌ Error en la carga de datos para la tabla '{table_name}': {e}")
        if conn:
            conn.rollback() # Revertir cambios si hay error
    finally:
        if conn:
            conn.close() # Cerrar conexión siempre