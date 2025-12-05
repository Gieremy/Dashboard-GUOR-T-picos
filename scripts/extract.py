# scripts/extract.py
from pyairtable import Table
from typing import List, Dict, Any

# Importa la configuración de Airtable
from scripts.config import (
    AIRTABLE_API_KEY, AIRTABLE_BASE_ID,
    AIRTABLE_TABLE_CLIENTES, AIRTABLE_TABLE_PRODUCTOS, AIRTABLE_TABLE_INVENTARIO,
    AIRTABLE_TABLE_PEDIDOS, AIRTABLE_TABLE_PARTIDAS
)

# --- DEFINICIÓN DE CAMPOS (Campos de Airtable/SmartSuite que quieres extraer) ---
# Los nombres deben coincidir exactamente con los headers de tus tablas
FIELDS_CLIENTES = [
    "Nombre del Cliente / Razón Social", "Tipo de Cliente", "RUC / ID Fiscal", "Contacto Principal",
    "Ubicación / Región", "Teléfono", "Correo Electrónico", "Ventas Totales (Soles)",
    "Última Fecha de Pedido"
]
FIELDS_PRODUCTOS = [
    "Nombre del Diseño", "Categoría", "Imagen de Referencia", "Ficha Técnica / Patrones",
    "Precio de Venta (Soles)",  "Materiales Requeridos","Lista de Pedidos","Costo Unitario (Soles)",
    "Margen Bruto Unitario (%)", "Estado del Diseño", "Notas de Producción"
]
FIELDS_INVENTARIO = [
    "Nombre del Material", "Tipo de Material", "Unidad de Medida", "Costo Unitario (Soles)",
    "Stock Actual", "Umbral de Reorden", "Estado de Stock", "Última Entrada",
    "Proveedor Principal"
]
FIELDS_PEDIDOS = [
    "ID Pedido", "Cliente", "Fecha de Pedido", "Fecha de Entrega Estimada", "Fecha de Entrega Real",
    "Estado del Pedido", "Artículos Solicitados", "Costo Total del Pedido", "Monto Total del Pedido (Soles)",
    "Margen Bruto (%)", "Notas de Logística"
]
FIELDS_PARTIDAS = [
    "ID Partida", "Orden Padre", "Producto", "Cantidad Pedida", "Precio Unitario Producto",
    "Costo Unitario Producto", "Subtotal Venta", "Subtotal Costo"
]

def _make_airtable_request(table_name: str, fields: list) -> list:
    """Función genérica para hacer solicitudes a Airtable."""
    print(f"Iniciando extracción de registros de {table_name}...")
    
    if not AIRTABLE_API_KEY or not AIRTABLE_BASE_ID:
        print("❌ ERROR: Las variables de Airtable no están configuradas.")
        return []
        
    try:
        # Inicializa la conexión con Airtable
        table = Table(AIRTABLE_API_KEY, AIRTABLE_BASE_ID, table_name)
        
        # El método all() maneja automáticamente la paginación y usa GET
        data = table.all(fields=fields)
        
        # Procesamos la respuesta para adaptarla a tu formato ETL (añadiendo el ID)
        extracted_data = []
        for record in data:
            record_fields = record.get('fields', {})
            record_fields['airtable_id'] = record.get('id') 
            extracted_data.append(record_fields)
        
        print(f"✅ Extracción de {table_name} completada. Registros obtenidos: {len(extracted_data)}")
        return extracted_data

    except Exception as e:
        print(f"❌ ERROR de Extracción de Airtable (Tabla: {table_name}): {e}")
        return []

# --- Funciones de Extracción para cada App (Dimensiones y Hechos) ---

def extract_clientes() -> List[Dict[str, Any]]:
    return _make_airtable_request(AIRTABLE_TABLE_CLIENTES, FIELDS_CLIENTES)

def extract_productos() -> List[Dict[str, Any]]:
    return _make_airtable_request(AIRTABLE_TABLE_PRODUCTOS, FIELDS_PRODUCTOS)

def extract_inventario() -> List[Dict[str, Any]]:
    return _make_airtable_request(AIRTABLE_TABLE_INVENTARIO, FIELDS_INVENTARIO)

# --- Hechos ---

def extract_pedidos_ventas() -> List[Dict[str, Any]]:
    return _make_airtable_request(AIRTABLE_TABLE_PEDIDOS, FIELDS_PEDIDOS)

def extract_partidas() -> List[Dict[str, Any]]:
    return _make_airtable_request(AIRTABLE_TABLE_PARTIDAS, FIELDS_PARTIDAS)