-- ####################################################################
-- 1. CREACIÓN DE TABLAS DE DIMENSIÓN
-- ####################################################################

-- DIM_CLIENTES
CREATE TABLE IF NOT EXISTS public.clientes (
    airtable_id TEXT PRIMARY KEY, -- Clave de la Fuente (FK en otras tablas)
    nombre_client TEXT NOT NULL,
    tipo_cliente TEXT,
    ruc_id_fiscal TEXT,
    contacto_prin TEXT,
    ubicacion TEXT,
    telefono TEXT,
    email TEXT,
    ventas_totales NUMERIC(12, 2),
    ultima_fecha DATE
);

-- DIM_PRODUCTOS
CREATE TABLE IF NOT EXISTS public.productos (
    airtable_id TEXT PRIMARY KEY,
    nombre_diseno TEXT NOT NULL,
    categoria TEXT,
    img_producto TEXT,
    precio_venta NUMERIC(10, 2),
    costo_unitario NUMERIC(10, 2),
    margen_bruto NUMERIC(4, 2), -- Porcentaje
    estado_diseno TEXT,
    notas_produc TEXT
);

-- DIM_INVENTARIO (Materiales)
CREATE TABLE IF NOT EXISTS public.inventario (
    airtable_id TEXT PRIMARY KEY,
    nombre_mate TEXT NOT NULL,
    tipo_mate TEXT,
    unidad_medicion TEXT,
    costo_unitario NUMERIC(10, 2),
    stock_actual NUMERIC(10, 2),
    umbral_reord NUMERIC(10, 2),
    estado_stock TEXT,
    ultima_entrad DATE,
    proveedor_id TEXT -- Podría ser FK a una tabla de proveedores si existiera
);

-- DIM_PEDIDOS (Cabecera de la Orden)
CREATE TABLE IF NOT EXISTS public.pedidos (
    airtable_id TEXT PRIMARY KEY,
    titulo TEXT NOT NULL,
    cliente_id TEXT REFERENCES public.clientes (airtable_id), -- FK a Dim_Clientes
    fecha_venta TIMESTAMP WITH TIME ZONE,
    fecha_entrega TIMESTAMP WITH TIME ZONE,
    estado_pedido TEXT,
    costo_total NUMERIC(10, 2),
    monto_total NUMERIC(10, 2),
    margen_bruto NUMERIC(4, 2), -- Porcentaje
    notas_logistic TEXT
);

-- DIM_FECHA (Generada por Python, como se propuso antes)
-- Es una dimensión crítica para el análisis temporal.
CREATE TABLE IF NOT EXISTS public.dim_fecha (
    fecha_key DATE PRIMARY KEY,
    anio SMALLINT NOT NULL,
    trimestre SMALLINT NOT NULL,
    mes SMALLINT NOT NULL,
    nombre_mes TEXT NOT NULL,
    dia_semana SMALLINT NOT NULL,
    nombre_dia_semana TEXT NOT NULL,
    es_fin_semana BOOLEAN NOT NULL,
    num_semana SMALLINT NOT NULL
);


-- ####################################################################
-- 2. CREACIÓN DE LA TABLA DE HECHOS (FACT TABLE)
-- ####################################################################

-- HECHOS_PARTIDAS_VENTA (Granularidad: una fila = una partida de un pedido)
CREATE TABLE IF NOT EXISTS public.hechos_partidas_venta (
    id BIGSERIAL PRIMARY KEY,
    
    -- Clave de la Fuente (Para control ETL)
    airtable_id TEXT UNIQUE NOT NULL,

    -- Claves Foráneas del Modelo Estrella
    -- Usamos la columna DATE de dim_fecha como FK. En el ETL usaremos la fecha de pedidos.
    fecha_key DATE NOT NULL REFERENCES public.dim_fecha (fecha_key), 
    cliente_key TEXT NOT NULL REFERENCES public.clientes (airtable_id),
    producto_key TEXT NOT NULL REFERENCES public.productos (airtable_id),
    pedido_key TEXT NOT NULL REFERENCES public.pedidos (airtable_id),

    -- Hechos/Métricas
    cantidad_vendida NUMERIC(10, 2) NOT NULL,
    precio_unitario_venta NUMERIC(10, 2) NOT NULL,
    costo_unitario_produccion NUMERIC(10, 2) NOT NULL,
    monto_venta NUMERIC(10, 2) NOT NULL,
    monto_costo NUMERIC(10, 2) NOT NULL,
    
    -- Columna calculada: Margen Bruto (Calculado en la DB, no en el ETL)
    margen_bruto NUMERIC(10, 2) GENERATED ALWAYS AS (monto_venta - monto_costo) STORED
);