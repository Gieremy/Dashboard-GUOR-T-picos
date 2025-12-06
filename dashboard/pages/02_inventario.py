# dashboard/pages/02_inventario.py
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
from utils.db_local import get_inventario

st.set_page_config(page_title="Análisis de Inventario", page_icon="📦")
st.title("📦 Análisis de Inventario")

st.success("✅ Conectado a Base de Datos Local")

@st.cache_data(ttl=300)
def load_inventario_data_cached():
    """Carga los datos de inventario desde Supabase."""
    try:
        return get_inventario()
    except Exception as e:
        st.warning(f"⚠️ Error al cargar datos: {e}")
        return pd.DataFrame()

df_inventario = load_inventario_data_cached()

if not df_inventario.empty:
    st.write(f"📦 Se encontraron {len(df_inventario)} registros de inventario")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Stock Total", int(df_inventario['stock_actual'].sum()))
    with col2:
        productos_bajo_stock = len(df_inventario[df_inventario['stock_actual'] < df_inventario['umbral_reord']])
        st.metric("Productos Bajo Stock", productos_bajo_stock)
    with col3:
        st.metric("Productos en Inventario", len(df_inventario))
    
    st.divider()
    st.subheader("📊 Datos de Inventario")
    st.dataframe(df_inventario, use_container_width=True)
else:
    st.info("ℹ️ No hay datos de inventario disponibles.")