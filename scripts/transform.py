import pandas as pd
import numpy as np

# Función auxiliar para campos de adjuntos (imágenes)
def _extract_first_attachment_url(attachments):
    """Extrae el URL del primer archivo adjunto en una lista de Airtable."""
    if isinstance(attachments, list) and attachments:
        return attachments[0].get('url', None)
    return None

# Función auxiliar para campos de enlace (Link Field)
def _extract_link_id(link_field):
    """Extrae el ID de un campo de enlace de Airtable."""
    if isinstance(link_field, list) and link_field:
        return link_field[0] 
    return None

# Función base para el pre-procesamiento
def _preprocess_df(raw_data: list, id_col: str) -> pd.DataFrame:
    """Crea el DataFrame a partir de la data cruda de Airtable. (Usando raw_data directamente)"""
    if not raw_data:
        return pd.DataFrame()
    df_transformed = pd.DataFrame(raw_data)
    return df_transformed

# --- 5 FUNCIONES DE TRANSFORMACIÓN ---

def transform_clientes(raw_clientes: list) -> pd.DataFrame:
    """Transforma la data de 'Contactos y Clientes' a la tabla 'clientes'."""
    df_transformed = _preprocess_df(raw_clientes, 'airtable_id')
    if df_transformed.empty: return pd.DataFrame()

    column_mapping = {
        'Nombre del Cliente / Razón Social': 'nombre_client', 
        'RUC / ID Fiscal': 'ruc_id_fiscal', 
        'Ventas Totales (Soles)': 'ventas_totales', 
        'Tipo de Cliente': 'tipo_cliente',
        'Contacto Principal': 'contacto_prin', 
        'Ubicación / Región': 'ubicacion',
        'Teléfono': 'telefono',
        'Correo Electrónico': 'email',
        'Última Fecha de Pedido': 'ultima_fecha'
    }
    df_transformed = df_transformed.rename(columns=column_mapping)
    
    df_clientes_final = df_transformed[[
        'airtable_id', 'nombre_client', 'tipo_cliente', 'ruc_id_fiscal', 
        'contacto_prin', 'ubicacion', 'telefono', 'email', 'ventas_totales', 'ultima_fecha'
    ]].copy()
    
    # Conversión de tipos y limpieza
    df_clientes_final['ventas_totales'] = pd.to_numeric(df_clientes_final['ventas_totales'], errors='coerce')
    df_clientes_final['ultima_fecha'] = pd.to_datetime(df_clientes_final['ultima_fecha'], errors='coerce', utc=True)
    df_clientes_final['email'] = df_clientes_final['email'].fillna('')

    print("Transformación de Clientes completada.")
    return df_clientes_final


def transform_productos(raw_productos: list) -> pd.DataFrame:
    """Transforma la data de 'Gestión de Productos y Diseño' a la tabla 'productos'."""
    df_transformed = _preprocess_df(raw_productos, 'airtable_id')
    if df_transformed.empty: return pd.DataFrame()
    
    # Procesamiento de Adjuntos
    df_transformed['img_producto'] = df_transformed['Imagen de Referencia'].apply(_extract_first_attachment_url)

    column_mapping = {
        'Nombre del Diseño': 'nombre_diseno',
        'Categoría': 'categoria',
        'Precio de Venta (Soles)': 'precio_venta',
        'Costo Unitario (Soles)': 'costo_unitario',
        'Margen Bruto Unitario (%)': 'margen_bruto', 
        'Estado del Diseño': 'estado_diseno',
        'Notas de Producción': 'notas_produc'
    }
    df_transformed = df_transformed.rename(columns=column_mapping)
    
    df_productos_final = df_transformed[[
        'airtable_id', 'nombre_diseno', 'categoria', 'img_producto',
        'precio_venta', 'costo_unitario', 'margen_bruto', 
        'estado_diseno', 'notas_produc'
    ]].copy()
    
    df_productos_final['precio_venta'] = pd.to_numeric(df_productos_final['precio_venta'], errors='coerce')
    df_productos_final['costo_unitario'] = pd.to_numeric(df_productos_final['costo_unitario'], errors='coerce')
    df_productos_final['margen_bruto'] = pd.to_numeric(df_productos_final['margen_bruto'], errors='coerce')

    print("Transformación de Productos completada.")
    return df_productos_final


def transform_inventario(raw_inventario: list) -> pd.DataFrame:
    """Transforma la data de 'Inventario y Materiales' a la tabla 'inventario'."""
    df_transformed = _preprocess_df(raw_inventario, 'airtable_id')
    if df_transformed.empty: return pd.DataFrame()
    
    df_transformed['proveedor_id'] = df_transformed['Proveedor Principal'].apply(_extract_link_id)

    column_mapping = {
        'Nombre del Material': 'nombre_mate',
        'Tipo de Material': 'tipo_mate',
        'Unidad de Medida': 'unidad_medicion',
        'Costo Unitario (Soles)': 'costo_unitario',
        'Stock Actual': 'stock_actual',
        'Umbral de Reorden': 'umbral_reord',
        'Estado de Stock': 'estado_stock',
        'Última Entrada': 'ultima_entrad',
        'Proveedor Principal': 'proveedor_link' 
    }
    df_transformed = df_transformed.rename(columns=column_mapping)
    
    df_inventario_final = df_transformed[[
        'airtable_id', 'nombre_mate', 'tipo_mate', 'unidad_medicion', 
        'costo_unitario', 'stock_actual', 'umbral_reord', 'estado_stock', 
        'ultima_entrad', 'proveedor_id'
    ]].copy()
    
    for col in ['costo_unitario', 'stock_actual', 'umbral_reord']:
        df_inventario_final[col] = pd.to_numeric(df_inventario_final[col], errors='coerce')
        
    df_inventario_final['ultima_entrad'] = pd.to_datetime(df_inventario_final['ultima_entrad'], errors='coerce', utc=True)
    df_inventario_final['proveedor_id'] = df_inventario_final['proveedor_id'].replace({np.nan: None})

    print("Transformación de Inventario completada.")
    return df_inventario_final


def transform_pedidos(raw_pedidos: list) -> pd.DataFrame:
    """Transforma la data de 'Órdenes de Pedido y Ventas' a la tabla 'pedidos'."""
    df_transformed = _preprocess_df(raw_pedidos, 'airtable_id')
    if df_transformed.empty: return pd.DataFrame()

    df_transformed['cliente_id'] = df_transformed['Cliente'].apply(_extract_link_id)

    column_mapping = {
        'ID Pedido': 'titulo', 
        'Cliente': 'cliente_link', 
        'Costo Total del Pedido': 'costo_total', 
        'Monto Total del Pedido (Soles)': 'monto_total', 
        'Margen Bruto (%)': 'margen_bruto', 
        # Resto del mapeo (Sin cambios):
        'Fecha de Venta': 'fecha_venta',
        'Fecha de Entrega Estimada': 'fecha_entrega',
        'Estado del Pedido': 'estado_pedido',
        'Notas de Logística': 'notas_logistic'
    }
    df_transformed = df_transformed.rename(columns=column_mapping)
    
    df_pedidos_final = df_transformed[[
        'airtable_id', 'titulo', 'cliente_id', 'fecha_venta', 'fecha_entrega', 
        'estado_pedido', 'costo_total', 'monto_total', 'margen_bruto', 'notas_logistic'
    ]].copy() 
    
    df_pedidos_final['costo_total'] = pd.to_numeric(df_pedidos_final['costo_total'], errors='coerce')
    df_pedidos_final['monto_total'] = pd.to_numeric(df_pedidos_final['monto_total'], errors='coerce')
    df_pedidos_final['margen_bruto'] = pd.to_numeric(df_pedidos_final['margen_bruto'], errors='coerce')
    df_pedidos_final['fecha_venta'] = pd.to_datetime(df_pedidos_final['fecha_venta'], errors='coerce', utc=True)
    df_pedidos_final['fecha_entrega'] = pd.to_datetime(df_pedidos_final['fecha_entrega'], errors='coerce', utc=True)
    
    df_pedidos_final['cliente_id'] = df_pedidos_final['cliente_id'].replace({np.nan: None})
    df_pedidos_final['notas_logistic'] = df_pedidos_final['notas_logistic'].fillna('')

    print("Transformación de Pedidos completada.")
    return df_pedidos_final


def transform_partidas(raw_partidas: list) -> pd.DataFrame:
    """Transforma la data de 'Partidas de Pedido' a la tabla 'partidas'."""
    df_transformed = _preprocess_df(raw_partidas, 'airtable_id')
    if df_transformed.empty: return pd.DataFrame()

    # Corregido: Sin prefijo en los campos de origen
    df_transformed['pedido_id'] = df_transformed['Orden Padre'].apply(_extract_link_id)
    df_transformed['producto_id'] = df_transformed['Producto'].apply(_extract_link_id)

    column_mapping = {
        'ID Partida': 'titulo',
        'Orden Padre': 'pedido_link', 
        'Producto': 'producto_link',
        'Cantidad Pedida': 'cantidad_ped',
        'Precio Unitario Producto': 'precio_unitari',
        'Costo Unitario Producto': 'costo_unitari',
        'Subtotal Venta': 'subtotal_venti',
        'Subtotal Costo': 'subtotal_costi'
    }
    df_transformed = df_transformed.rename(columns=column_mapping)
    
    df_partidas_final = df_transformed[[
        'airtable_id', 'titulo', 'pedido_id', 'producto_id', 'cantidad_ped', 
        'precio_unitari', 'costo_unitari', 'subtotal_venti', 'subtotal_costi'
    ]].copy()

    for col in ['cantidad_ped', 'precio_unitari', 'costo_unitari', 'subtotal_venti', 'subtotal_costi']:
        df_partidas_final[col] = pd.to_numeric(df_partidas_final[col], errors='coerce')
    
    df_partidas_final['pedido_id'] = df_partidas_final['pedido_id'].replace({np.nan: None})
    df_partidas_final['producto_id'] = df_partidas_final['producto_id'].replace({np.nan: None})
    
    print("Transformación de Partidas completada.")
    return df_partidas_final

def transform_hechos_partidas_venta(raw_partidas: list, raw_pedidos: list) -> pd.DataFrame:
    """
    Combina las Partidas con los Pedidos para crear la Tabla de Hechos (Fact Table).
    """
    df_partidas = transform_partidas(raw_partidas) # Usamos la función ya definida
    df_pedidos = transform_pedidos(raw_pedidos)   # Usamos la función ya definida

    if df_partidas.empty or df_pedidos.empty: 
        print("⚠️ No hay suficientes datos para crear la tabla de Hechos de Venta.")
        return pd.DataFrame()

    # 1. Seleccionar solo las columnas necesarias de Pedidos (Dimensión)
    # Renombramos 'smartsuite_id' a 'pedido_id' para la unión
    df_pedidos_lite = df_pedidos[['smartsuite_id', 'fecha_venta']].copy()
    df_pedidos_lite = df_pedidos_lite.rename(columns={'smartsuite_id': 'pedido_id'})

    # 2. Unir Partidas (Granularidad) con Pedidos (Fecha)
    # Usamos 'pedido_id' como clave de enlace.
    df_hechos = pd.merge(
        df_partidas,
        df_pedidos_lite,
        on='pedido_id',
        how='left' # LEFT JOIN para mantener todas las partidas
    )
    
    # 3. Mapeo final a la estructura del Data Warehouse
    column_mapping = {
        # Claves de la fuente y foráneas (ID del DW son los IDs de Airtable)
        'smartsuite_id': 'airtable_id',          # ID de la Partida
        'fecha_venta': 'fecha_key',              # Fecha (Clave de la Dimensión Fecha)
        'cliente_id': 'cliente_key',             # ID del Cliente (FK)
        'producto_id': 'producto_key',           # ID del Producto (FK)
        'pedido_id': 'pedido_key',               # ID del Pedido (FK)
        
        # Hechos/Métricas
        'cantidad_ped': 'cantidad_vendida',
        'precio_unitari': 'precio_unitario_venta',
        'costo_unitari': 'costo_unitario_produccion',
        'subtotal_venti': 'monto_venta',
        'subtotal_costi': 'monto_costo'
    }
    
    df_hechos = df_hechos.rename(columns=column_mapping)
    
    # 4. Seleccionar y reordenar las columnas finales
    df_hechos_final = df_hechos[[
        'airtable_id', 'fecha_key', 'cliente_key', 'producto_key', 'pedido_key',
        'cantidad_vendida', 'precio_unitario_venta', 'costo_unitario_produccion',
        'monto_venta', 'monto_costo'
    ]].copy()
    
    # Limpieza de Nulos (Si hay nulos, la FK fallará)
    df_hechos_final.dropna(subset=['fecha_key', 'cliente_key', 'producto_key', 'pedido_key'], inplace=True)
    
    print("Transformación de Hechos de Venta completada.")
    return df_hechos_final