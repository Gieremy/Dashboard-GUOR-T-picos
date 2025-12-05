# dashboard/pages/02_inventario.py
import streamlit as st
import pandas as pd
from dashboard.utils.db_connection import get_supabase_client
import plotly.express as px

st.set_page_config(title="Análisis de Inventario", page_icon="📦")
st.title("📦 Análisis de Inventario y Materiales")

supabase = get_supabase_client()

@st.cache_data(ttl=600)
def load_inventario_data():
    """Carga la tabla de inventario."""
    try:
        response = supabase.table('inventario').select('*').execute()
        return pd.DataFrame(response.data)
    except Exception as e:
        st.error(f"Error al cargar datos de Inventario: {e}")
        return pd.DataFrame()

df_inventario = load_inventario_data()

if df_inventario.empty:
    st.warning("No se puede mostrar el dashboard de Inventario. Tabla vacía.")
else:
    # Asegurarse de que las columnas numéricas sean float
    df_inventario['stock_actual'] = pd.to_numeric(df_inventario['stock_actual'], errors='coerce')
    df_inventario['umbral_reord'] = pd.to_numeric(df_inventario['umbral_reord'], errors='coerce')

    st.subheader("Estado de Stock por Material")
    st.dataframe(df_inventario[['nombre_mate', 'stock_actual', 'umbral_reord', 'estado_stock', 'costo_unitario']])

    # Filtro de bajo stock
    stock_bajo = df_inventario[df_inventario['stock_actual'] <= df_inventario['umbral_reord']]
    
    if not stock_bajo.empty:
        st.warning(f"🚨 ¡ALERTA! {len(stock_bajo)} materiales están bajo el umbral de reorden.")
        st.dataframe(stock_bajo[['nombre_mate', 'stock_actual', 'umbral_reord']])
    else:
        st.success("🎉 Todos los materiales están por encima del umbral de reorden.")

    # Gráfico de Inventario vs Umbral
    st.subheader("Inventario vs. Umbral de Reorden")
    df_plot = df_inventario.melt(id_vars='nombre_mate', value_vars=['stock_actual', 'umbral_reord'],
                                 var_name='Tipo de Valor', value_name='Cantidad')
    fig = px.bar(df_plot, x='nombre_mate', y='Cantidad', color='Tipo de Valor', barmode='group')
    st.plotly_chart(fig, use_container_width=True)