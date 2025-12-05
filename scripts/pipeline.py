# scripts/pipeline.py

from scripts.extract import (
    extract_clientes, extract_productos, extract_inventario,
    extract_pedidos_ventas, extract_partidas 
)
from scripts.transform import (
    transform_productos, transform_pedidos, transform_clientes, 
    transform_partidas, transform_inventario, transform_hechos_partidas_venta
)
from scripts.load import load_data_frame
import time

def run_etl_pipeline():
    """Ejecuta el pipeline completo de Airtable -> Supabase, respetando las dependencias."""
    start_time = time.time()
    print("=============================================")
    print("🚀 INICIO del Pipeline ETL: Carga completa de Dimensiones y Hechos")
    print("=============================================")

    # -----------------------------------------------
    # --- FASE 1: EXTRACCIÓN de DIMENSIONES (RAW) ---
    # -----------------------------------------------
    print("\n--- FASE 1: EXTRACCIÓN de DIMENSIONES ---")
    
    # Extraer Clientes
    raw_clientes = extract_clientes()
    
    # Extraer Productos
    raw_productos = extract_productos()
    
    # Extraer Inventario
    raw_inventario = extract_inventario()

    # ----------------------------------------------------
    # --- FASE 2: TRANSFORMACIÓN de DIMENSIONES (a DataFrame) ---
    # ----------------------------------------------------
    print("\n--- FASE 2: TRANSFORMACIÓN de DIMENSIONES ---")
    
    df_clientes = transform_clientes(raw_clientes)
    df_productos = transform_productos(raw_productos) 
    df_inventario = transform_inventario(raw_inventario)

    # --------------------------------------------
    # --- FASE 3: CARGA de DIMENSIONES (Supabase) ---
    # --------------------------------------------
    print("\n--- FASE 3: CARGA de DIMENSIONES ---")
    
    # Cargar las dimensiones: CLIENTES, PRODUCTOS, INVENTARIO
    load_data_frame(df_clientes, 'clientes', if_exists='replace') 
    load_data_frame(df_productos, 'productos', if_exists='replace') 
    load_data_frame(df_inventario, 'inventario', if_exists='replace') 


    # ----------------------------------------------------
    # --- FASE 4: EXTRACCIÓN, TRANSFORMACIÓN Y CARGA de HECHOS ---
    # ----------------------------------------------------
    print("\n--- FASE 4: EXTRACCIÓN, TRANSFORMACIÓN Y CARGA de HECHOS ---")
    
    # 4a. Pedidos (Hecho principal)
    raw_pedidos = extract_pedidos_ventas()  # <-- Nombre de función corregido
    df_pedidos = transform_pedidos(raw_pedidos)
    # Cargar pedidos, que depende de 'clientes'
    load_data_frame(df_pedidos, 'pedidos', if_exists='replace')

    # 4b. Partidas (Hecho de detalle)
    raw_partidas = extract_partidas()
    df_partidas = transform_partidas(raw_partidas)

    # 4.1 TRANSFORMACIÓN DE HECHOS
    df_hechos_venta = transform_hechos_partidas_venta(raw_partidas, raw_pedidos)
    
    # 4.2 CARGA DE HECHOS
    load_data_frame(df_hechos_venta, 'hechos_partidas_venta', if_exists='replace')
    # Cargar partidas, que depende de 'pedidos' y 'productos'
    load_data_frame(df_partidas, 'partidas', if_exists='replace') 

    # -------------------------------
    # --- FASE 5: FIN DEL PROCESO ---
    # -------------------------------
    end_time = time.time()
    duration = end_time - start_time
    print("=============================================")
    print(f"✨ Pipeline ETL finalizado con éxito. Duración: {duration:.2f} segundos.")
    print("=============================================")

if __name__ == '__main__':
    run_etl_pipeline()