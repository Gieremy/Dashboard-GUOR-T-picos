# dashboard/pages/01_ventas.py
import streamlit as st
import pandas as pd
from dashboard.utils.db_connection import get_supabase_client
import plotly.express as px

st.set_page_config(title="Análisis de Ventas", page_icon="💰")
st.title("💰 Análisis de Ventas y Rendimiento")

supabase = get_supabase_client()

@st.cache_data(ttl=600)
def load_ventas_data():
    """Carga los hechos de ventas y sus dimensiones relacionadas."""
    try:
        # Consulta la tabla de hechos (la más grande)
        query = """
        SELECT
            h.monto_venta, h.monto_costo, h.margen_bruto,
            df.nombre_mes, dp.nombre_diseno, dc.nombre_client
        FROM hechos_partidas_venta h
        JOIN dim_fecha df ON h.fecha_key = df.fecha_key
        JOIN productos dp ON h.producto_key = dp.airtable_id
        JOIN clientes dc ON h.cliente_key = dc.airtable_id
        LIMIT 500
        """
        response = supabase.rpc('execute_query', {'query_string': query}).execute()
        
        # Nota: La sintaxis de RPC puede variar o puedes usar la función 'from' si está configurada para SQL directo.
        # Simplificación: Usaremos la conexión directa al FROM de la tabla de hechos si falla el RPC.
        
        # Intento de consulta directa a la tabla de hechos (menos ideal, pero más simple)
        response = supabase.table('hechos_partidas_venta').select('*').limit(500).execute()
        return pd.DataFrame(response.data)

    except Exception as e:
        st.error(f"Error al cargar datos de Ventas. Asegúrate de que las tablas estén pobladas: {e}")
        return pd.DataFrame()

df_ventas = load_ventas_data()

if df_ventas.empty:
    st.warning("No se puede mostrar el dashboard de Ventas. Datos de hechos vacíos.")
else:
    # 1. KPIs
    col1, col2, col3 = st.columns(3)
    total_ventas = df_ventas['monto_venta'].sum()
    total_costo = df_ventas['monto_costo'].sum()
    margen_total = total_ventas - total_costo
    margen_pct = (margen_total / total_ventas) * 100 if total_ventas else 0

    with col1:
        st.metric("Total Ventas (S/)", f"S/ {total_ventas:,.2f}")
    with col2:
        st.metric("Margen Total (S/)", f"S/ {margen_total:,.2f}")
    with col3:
        st.metric("Margen %", f"{margen_pct:.1f}%")

    # 2. Gráfico: Top 10 Productos por Venta
    st.subheader("Productos con Mayor Ingreso")
    # Nota: Esto requiere la columna 'nombre_diseno' del JOIN que simplificamos.
    # Usando solo las claves por ahora.
    top_productos = df_ventas.groupby('producto_key')['monto_venta'].sum().nlargest(10).reset_index()
    fig = px.bar(top_productos, x='producto_key', y='monto_venta', 
                 title="Top 10 Productos por Monto de Venta", 
                 color='monto_venta')
    st.plotly_chart(fig, use_container_width=True)