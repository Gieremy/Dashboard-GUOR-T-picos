# dashboard/pages/03_clientes.py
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
from utils.db_local import get_clientes

st.set_page_config(page_title="Análisis de Clientes", page_icon="👥")
st.title("👥 Análisis de Clientes")

st.success("✅ Conectado a Base de Datos Local")

@st.cache_data(ttl=300)
def load_clientes_data_cached():
    """Carga los datos de clientes desde Supabase."""
    try:
        return get_clientes()
    except Exception as e:
        st.warning(f"⚠️ Error al cargar datos: {e}")
        return pd.DataFrame()

df_clientes = load_clientes_data_cached()

if not df_clientes.empty:
    st.write(f"👥 Se encontraron {len(df_clientes)} clientes")
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Total de Clientes", len(df_clientes))
    with col2:
        activos = len(df_clientes[df_clientes['estado'] == 'Activo'])
        st.metric("Clientes Activos", activos)
    
    st.divider()
    st.subheader("📊 Datos de Clientes")
    st.dataframe(df_clientes, use_container_width=True)
else:
    st.info("ℹ️ No hay datos de clientes disponibles.")