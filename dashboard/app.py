# dashboard/app.py
import streamlit as st
import pandas as pd
from utils.db_connection import get_supabase_client

# Configuración inicial de la página
st.set_page_config(
    page_title="GUOR Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("🏭 Modas y Estilos GUOR - Dashboard Analítico")

# Conexión a Supabase
# Esta conexión usará las variables de entorno cargadas por Docker/CodeSpaces
supabase = get_supabase_client()

# --- 1. Métrica Principal: Ventas Totales ---
@st.cache_data(ttl=600) # Almacena en caché los datos por 10 minutos
def fetch_kpis():
    """Obtiene datos agregados de ventas de la tabla de hechos."""
    try:
        # Aquí usamos la tabla de hechos que definimos
        response = supabase.table('hechos_partidas_venta').select('monto_venta').execute()
        
        # Calcular el monto total de ventas
        total_ventas = sum([r['monto_venta'] for r in response.data])
        total_pedidos_res = supabase.table('pedidos').select('*', count='exact').execute()
        total_pedidos = total_pedidos_res.count
        
        return total_ventas, total_pedidos

    except Exception as e:
        st.error(f"Error al conectar o consultar Supabase: {e}")
        return 0, 0

total_ventas, total_pedidos = fetch_kpis()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Ventas Totales", f"S/ {total_ventas:,.2f}")

with col2:
    st.metric("Total Pedidos", total_pedidos)

with col3:
    # Si quieres calcular un margen bruto total (necesitas columna monto_costo en hechos)
    # Ejemplo: st.metric("Margen Bruto", f"{margen_bruto_porcentaje:.1f}%")
    st.metric("Margen Bruto", "Calculando...")

with col4:
    # Ejemplo: st.metric("Clientes Activos", clientes_activos)
    st.metric("Clientes Activos", "Calculando...")

st.subheader("📈 Análisis Detallado de Partidas de Venta")

# --- 2. Gráfico de Datos Crudos (Para verificación) ---
@st.cache_data(ttl=600)
def fetch_data(table_name):
    """Obtiene datos de una tabla."""
    response = supabase.table(table_name).select('*').limit(100).execute()
    return pd.DataFrame(response.data)

df_hechos = fetch_data('hechos_partidas_venta')

if not df_hechos.empty:
    st.dataframe(df_hechos)
else:
    st.warning("No hay datos en la tabla de hechos. El ETL no ha cargado correctamente.")


# --- 3. Gráfico de Tendencia (Requiere Dimensión Fecha) ---
st.subheader("Tendencia de Ventas (por Día)")
# Esto solo funcionará si 'dim_fecha' y 'hechos_partidas_venta' están poblados
try:
    if not df_hechos.empty:
        # Ejemplo muy simple: Agrupar por fecha_key
        ventas_por_fecha = df_hechos.groupby('fecha_key')['monto_venta'].sum().reset_index()
        ventas_por_fecha['fecha_key'] = pd.to_datetime(ventas_por_fecha['fecha_key'])
        
        st.line_chart(ventas_por_fecha, x='fecha_key', y='monto_venta')
except Exception as e:
    st.info("Necesitas datos para ver la tendencia de ventas.")