# dashboard/app.py
import streamlit as st
import pandas as pd
import sys
import os
from pathlib import Path

# Agregar el directorio padre al path para importar
sys.path.insert(0, str(Path(__file__).parent.parent))

# Cargar variables de entorno antes de cualquier otra importación
from dotenv import load_dotenv
env_path = Path(__file__).parent.parent / ".env"
load_dotenv(env_path)

# Importar función de datos desde BD local
from dashboard.utils.db_local import get_ventas, get_productos, get_clientes

# Configuración inicial de la página
st.set_page_config(
    page_title="GUOR Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("🏭 Modas y Estilos GUOR - Dashboard Analítico")

# Inicializar conexión a BD local
st.success("✅ Conectado a Base de Datos Local")

# --- 1. Métrica Principal: Ventas Totales ---
@st.cache_data(ttl=300)
def fetch_kpis():
    """Obtiene datos agregados de ventas desde Supabase."""
    try:
        df_ventas = get_ventas()
        
        if not df_ventas.empty:
            total_ventas = df_ventas['monto_venta'].sum()
            total_pedidos = len(df_ventas)
        else:
            total_ventas = 0
            total_pedidos = 0
        
        return total_ventas, total_pedidos

    except Exception as e:
        st.warning(f"⚠️ No se pudo obtener datos de ventas: {e}")
        return 0, 0

total_ventas, total_pedidos = fetch_kpis()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Ventas Totales", f"${total_ventas:,.2f}")

with col2:
    st.metric("Total de Transacciones", total_pedidos)

with col3:
    try:
        df_prod = get_productos()
        margen_promedio = (df_prod['margen_bruto'].mean() * 100) if not df_prod.empty else 0
        st.metric("Margen Bruto Promedio", f"{margen_promedio:.1f}%")
    except:
        st.metric("Margen Bruto", "N/A")

with col4:
    try:
        df_clientes = get_clientes()
        st.metric("Total de Clientes", len(df_clientes))
    except:
        st.metric("Total de Clientes", "N/A")

st.subheader("📈 Análisis Detallado de Ventas")

# --- 2. Datos de Ventas ---
@st.cache_data(ttl=300)
def fetch_ventas():
    """Obtiene datos de ventas."""
    try:
        return get_ventas()
    except Exception as e:
        st.warning(f"No se pudo obtener datos: {e}")
        return pd.DataFrame()

df_hechos = fetch_ventas()

if not df_hechos.empty:
    st.write(f"📊 Se encontraron {len(df_hechos)} registros de ventas")
    st.dataframe(df_hechos, use_container_width=True)
else:
    st.info("ℹ️ No hay datos en la tabla de ventas.")
