-- database/migrations/002_create_views.sql

-- -----------------------------------------------------------
-- VISTA ANALÍTICA DE VENTAS (Une Hechos y todas las Dimensiones)
-- -----------------------------------------------------------
CREATE OR REPLACE VIEW vista_ventas_analitico AS
SELECT
    -- Identificadores y Fechas
    h.airtable_id AS partida_id,
    p.airtable_id AS pedido_id,
    df.fecha_key,
    df.anio,
    df.nombre_mes,

    -- Dimensiones de Pedido
    p.estado_pedido,

    -- Dimensiones de Cliente
    c.nombre_client,
    c.tipo_cliente,
    c.ubicacion,

    -- Dimensiones de Producto
    pr.nombre_diseno,
    pr.categoria,

    -- Hechos/Métricas
    h.cantidad_vendida,
    h.precio_unitario_venta,
    h.costo_unitario_produccion,
    h.monto_venta,
    h.monto_costo,
    h.margen_bruto
    
FROM hechos_partidas_venta h
JOIN dim_fecha df ON h.fecha_key = df.fecha_key
JOIN pedidos p ON h.pedido_key = p.airtable_id
JOIN clientes c ON h.cliente_key = c.airtable_id
JOIN productos pr ON h.producto_key = pr.airtable_id;

-- -----------------------------------------------------------
-- VISTA DE INVENTARIO CRÍTICO (Para alertas en el dashboard)
-- -----------------------------------------------------------
CREATE OR REPLACE VIEW vista_inventario_critico AS
SELECT
    nombre_mate,
    tipo_mate,
    stock_actual,
    umbral_reord,
    stock_actual - umbral_reord AS diferencia_stock,
    costo_unitario
FROM inventario
WHERE stock_actual <= umbral_reord
ORDER BY diferencia_stock ASC;