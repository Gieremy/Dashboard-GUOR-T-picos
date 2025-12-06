# dashboard/pages/04_productos.py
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
from utils.db_local import get_productos

st.set_page_config(page_title="Análisis de Productos", page_icon="👚")
st.title("👚 Análisis de Productos")

st.success("✅ Conectado a Base de Datos Local")

@st.cache_data(ttl=300)
def load_productos_data_cached():
    """Carga los datos de productos desde Supabase."""
    try:
        return get_productos()
    except Exception as e:
        st.warning(f"⚠️ Error al cargar datos: {e}")
        return pd.DataFrame()

df_productos = load_productos_data_cached()

if not df_productos.empty:
    st.write(f"👚 Se encontraron {len(df_productos)} productos")
    
    df_productos['precio_venta'] = pd.to_numeric(df_productos['precio_venta'], errors='coerce')
    df_productos['costo_unitario'] = pd.to_numeric(df_productos['costo_unitario'], errors='coerce')
    df_productos['margen_bruto'] = pd.to_numeric(df_productos['margen_bruto'], errors='coerce') * 100
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total de Productos", len(df_productos))
    with col2:
        st.metric("Precio Promedio", f"${df_productos['precio_venta'].mean():.2f}")
    with col3:
        st.metric("Margen Promedio", f"{df_productos['margen_bruto'].mean():.1f}%")
    with col4:
        st.metric("Ingresos Potenciales", f"${(df_productos['precio_venta'] * 10).sum():.2f}")
    
    st.divider()
    st.subheader("📊 Datos de Productos")
    st.dataframe(df_productos, use_container_width=True)
else:
    st.info("ℹ️ No hay datos de productos disponibles.")