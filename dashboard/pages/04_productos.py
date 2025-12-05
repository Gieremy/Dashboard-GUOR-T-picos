# dashboard/pages/04_productos.py
import streamlit as st
import pandas as pd
from dashboard.utils.db_connection import get_supabase_client
import plotly.express as px

st.set_page_config(title="Análisis de Productos", page_icon="👚")
st.title("👚 Productos, Costos y Rentabilidad")

supabase = get_supabase_client()

@st.cache_data(ttl=600)
def load_productos_data():
    """Carga la tabla de productos."""
    try:
        response = supabase.table('productos').select('*').limit(100).execute()
        return pd.DataFrame(response.data)
    except Exception as e:
        st.error(f"Error al cargar datos de Productos: {e}")
        return pd.DataFrame()

df_productos = load_productos_data()

if df_productos.empty:
    st.warning("No se puede mostrar el dashboard de Productos. Tabla vacía.")
else:
    df_productos['precio_venta'] = pd.to_numeric(df_productos['precio_venta'], errors='coerce')
    df_productos['costo_unitario'] = pd.to_numeric(df_productos['costo_unitario'], errors='coerce')
    df_productos['margen_bruto'] = pd.to_numeric(df_productos['margen_bruto'], errors='coerce') * 100 # Convertir a porcentaje

    # 1. Gráfico de Categoría
    st.subheader("Distribución por Categoría")
    conteo_categorias = df_productos['categoria'].value_counts().reset_index()
    conteo_categorias.columns = ['Categoría', 'Conteo']
    fig_cat = px.bar(conteo_categorias, x='Categoría', y='Conteo', 
                     title='Número de Diseños por Categoría')
    st.plotly_chart(fig_cat, use_container_width=True)

    # 2. Productos por Rentabilidad (Margen Bruto)
    st.subheader("Rentabilidad de Diseños")
    fig_rent = px.scatter(df_productos, x='precio_venta', y='margen_bruto', 
                         color='estado_diseno', 
                         hover_name='nombre_diseno',
                         title='Margen Bruto vs. Precio de Venta')
    st.plotly_chart(fig_rent, use_container_width=True)

    # 3. Datos crudos
    st.subheader("Detalle de Diseños")
    st.dataframe(df_productos[['nombre_diseno', 'categoria', 'precio_venta', 'costo_unitario', 'margen_bruto', 'estado_diseno']])