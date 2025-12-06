# dashboard/pages/05_ingresar_datos.py
import sys
import os
from pathlib import Path
from dotenv import load_dotenv

# Cargar variables de entorno
env_path = Path(__file__).parent.parent.parent / ".env"
load_dotenv(env_path)

# Agregar el directorio de utils al path
sys.path.insert(0, str(Path(__file__).parent.parent))

import streamlit as st
import pandas as pd
from datetime import datetime
from utils.db_local import (
    get_clientes, insert_cliente,
    get_productos, insert_producto,
    get_inventario, insert_inventario, update_inventario_stock,
    get_ventas, insert_venta
)

st.set_page_config(page_title="Ingresar Datos", page_icon="➕")
st.title("➕ Ingresar Datos")

st.info("📝 Aquí puedes ingresar nuevos datos a la BD en la nube (Supabase)")

# Tabs para diferentes tipos de datos
tab1, tab2, tab3, tab4 = st.tabs(["Clientes", "Productos", "Inventario", "Ventas"])

# ==================== TAB 1: CLIENTES ====================
with tab1:
    st.subheader("Agregar Nuevo Cliente")
    
    col1, col2 = st.columns(2)
    
    with col1:
        nombre = st.text_input("Nombre", key="cliente_nombre")
        email = st.text_input("Email", key="cliente_email")
        telefono = st.text_input("Teléfono", key="cliente_telefono")
    
    with col2:
        ciudad = st.text_input("Ciudad", key="cliente_ciudad")
        estado = st.selectbox("Estado", ["Activo", "Inactivo"], key="cliente_estado")
    
    if st.button("Guardar Cliente", key="btn_cliente"):
        if nombre and email:
            try:
                resultado = insert_cliente(nombre, email, telefono, ciudad, estado)
                st.success(f"✅ Cliente '{nombre}' guardado exitosamente")
                st.rerun()
            except Exception as e:
                st.error(f"❌ Error: {e}")
        else:
            st.warning("⚠️ Por favor completa nombre y email")
    
    st.divider()
    st.subheader("Clientes Registrados")
    df_clientes = get_clientes()
    if not df_clientes.empty:
        st.dataframe(df_clientes, use_container_width=True)
    else:
        st.info("No hay clientes registrados")

# ==================== TAB 2: PRODUCTOS ====================
with tab2:
    st.subheader("Agregar Nuevo Producto")
    
    col1, col2 = st.columns(2)
    
    with col1:
        nombre_prod = st.text_input("Nombre del Producto", key="prod_nombre")
        descripcion = st.text_area("Descripción", key="prod_desc")
        precio_venta = st.number_input("Precio de Venta", min_value=0.0, step=0.01, key="prod_precio")
        costo_unitario = st.number_input("Costo Unitario", min_value=0.0, step=0.01, key="prod_costo")
    
    with col2:
        categoria = st.text_input("Categoría (ej: Blusas, Pantalones)", key="prod_categoria")
        talla = st.selectbox("Talla", ["XS", "S", "M", "L", "XL", "XXL"], key="prod_talla")
        color = st.text_input("Color", key="prod_color")
    
    if st.button("Guardar Producto", key="btn_producto"):
        if nombre_prod and precio_venta > 0:
            try:
                resultado = insert_producto(nombre_prod, descripcion, precio_venta, costo_unitario, categoria, talla, color)
                st.success(f"✅ Producto '{nombre_prod}' guardado exitosamente")
                st.rerun()
            except Exception as e:
                st.error(f"❌ Error: {e}")
        else:
            st.warning("⚠️ Por favor completa nombre y precio")
    
    st.divider()
    st.subheader("Productos Registrados")
    df_productos = get_productos()
    if not df_productos.empty:
        st.dataframe(df_productos, use_container_width=True)
    else:
        st.info("No hay productos registrados")

# ==================== TAB 3: INVENTARIO ====================
with tab3:
    st.subheader("Agregar/Actualizar Inventario")
    
    df_productos = get_productos()
    
    if df_productos.empty:
        st.warning("⚠️ Primero debe crear productos")
    else:
        col1, col2 = st.columns(2)
        
        with col1:
            producto_seleccionado = st.selectbox(
                "Seleccionar Producto",
                df_productos['nombre'].tolist(),
                key="inv_producto"
            )
            producto_id = df_productos[df_productos['nombre'] == producto_seleccionado].iloc[0]['id']
            
            stock_actual = st.number_input("Stock Actual", min_value=0, step=1, key="inv_stock")
            stock_minimo = st.number_input("Stock Mínimo", min_value=0, step=1, key="inv_minimo")
        
        with col2:
            umbral_reord = st.number_input("Umbral de Reorden", min_value=0, step=1, key="inv_umbral")
            ubicacion = st.text_input("Ubicación en Almacén", key="inv_ubicacion")
        
        if st.button("Guardar Inventario", key="btn_inventario"):
            if stock_actual >= 0:
                try:
                    resultado = insert_inventario(
                        producto_id, 
                        producto_seleccionado, 
                        stock_actual, 
                        stock_minimo, 
                        umbral_reord, 
                        ubicacion
                    )
                    st.success(f"✅ Inventario de '{producto_seleccionado}' guardado")
                    st.rerun()
                except Exception as e:
                    st.error(f"❌ Error: {e}")
    
    st.divider()
    st.subheader("Inventario Actual")
    df_inventario = get_inventario()
    if not df_inventario.empty:
        st.dataframe(df_inventario, use_container_width=True)
        
        # Alertas de bajo stock
        st.subheader("⚠️ Productos con Bajo Stock")
        bajo_stock = df_inventario[df_inventario['stock_actual'] < df_inventario['umbral_reord']]
        if not bajo_stock.empty:
            st.dataframe(bajo_stock, use_container_width=True)
        else:
            st.success("✅ Todos los productos tienen stock adecuado")
    else:
        st.info("No hay registros de inventario")

# ==================== TAB 4: VENTAS ====================
with tab4:
    st.subheader("Registrar Nueva Venta")
    
    df_productos = get_productos()
    df_clientes = get_clientes()
    
    if df_productos.empty or df_clientes.empty:
        st.warning("⚠️ Primero debe crear productos y clientes")
    else:
        col1, col2 = st.columns(2)
        
        with col1:
            fecha_venta = st.date_input("Fecha de Venta", key="venta_fecha")
            
            producto_seleccionado = st.selectbox(
                "Seleccionar Producto",
                df_productos['nombre'].tolist(),
                key="venta_producto"
            )
            producto_info = df_productos[df_productos['nombre'] == producto_seleccionado].iloc[0]
            producto_id = producto_info['id']
            precio_unitario = producto_info['precio_venta']
            
            cantidad = st.number_input("Cantidad", min_value=1, step=1, key="venta_cantidad")
        
        with col2:
            cliente_seleccionado = st.selectbox(
                "Seleccionar Cliente",
                df_clientes['nombre'].tolist(),
                key="venta_cliente"
            )
            cliente_info = df_clientes[df_clientes['nombre'] == cliente_seleccionado].iloc[0]
            cliente_id = cliente_info['id']
            
            # Mostrar cálculo de monto
            monto_total = cantidad * precio_unitario
            st.metric("Monto Total", f"${monto_total:,.2f}")
        
        if st.button("Guardar Venta", key="btn_venta"):
            try:
                resultado = insert_venta(
                    str(fecha_venta),
                    producto_id,
                    producto_seleccionado,
                    cantidad,
                    precio_unitario,
                    cliente_id,
                    cliente_seleccionado
                )
                st.success(f"✅ Venta registrada: {cantidad} x {producto_seleccionado} a {cliente_seleccionado}")
                st.rerun()
            except Exception as e:
                st.error(f"❌ Error: {e}")
    
    st.divider()
    st.subheader("Historial de Ventas")
    df_ventas = get_ventas()
    if not df_ventas.empty:
        st.dataframe(df_ventas, use_container_width=True)
        
        # Resumen de ventas
        st.subheader("📊 Resumen")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total de Ventas", f"${df_ventas['monto_venta'].sum():,.2f}")
        with col2:
            st.metric("Cantidad de Transacciones", len(df_ventas))
        with col3:
            st.metric("Venta Promedio", f"${df_ventas['monto_venta'].mean():,.2f}")
    else:
        st.info("No hay ventas registradas")
