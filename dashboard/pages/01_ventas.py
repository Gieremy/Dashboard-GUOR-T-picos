# dashboard/pages/01_ventas.py
import sys
import os
from pathlib import Path
from dotenv import load_dotenv

# Cargar variables de entorno
env_path = Path(__file__).parent.parent.parent / ".env"
load_dotenv(env_path)

import streamlit as st
import pandas as pd
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from utils.db_local import get_ventas

st.set_page_config(page_title="Análisis de Ventas", page_icon="💰")
st.title("💰 Análisis de Ventas y Rendimiento")

st.success("✅ Conectado a Base de Datos Local")

@st.cache_data(ttl=300)
def load_ventas_data_cached():
    """Carga los datos de ventas desde Supabase."""
    try:
        return get_ventas()
    except Exception as e:
        st.warning(f"⚠️ Error al cargar datos: {e}")
        return pd.DataFrame()

df_ventas = load_ventas_data_cached()

if not df_ventas.empty:
    st.write(f"📊 Se encontraron {len(df_ventas)} registros de ventas")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total de Ventas", f"${df_ventas['monto_venta'].sum():.2f}")
    with col2:
        st.metric("Cantidad de Transacciones", len(df_ventas))
    with col3:
        st.metric("Venta Promedio", f"${df_ventas['monto_venta'].mean():.2f}")
    with col4:
        st.metric("Ticket Máximo", f"${df_ventas['monto_venta'].max():.2f}")
    
    st.divider()
    st.subheader("📊 Datos de Ventas")
    st.dataframe(df_ventas, use_container_width=True)
else:
    st.info("ℹ️ No hay datos de ventas disponibles.")