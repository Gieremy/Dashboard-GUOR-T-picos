-- database/migrations/003_create_indexes.sql

-- -----------------------------------------------------------
-- ÍNDICES PARA TABLA DE HECHOS (Crucial para el rendimiento)
-- -----------------------------------------------------------
-- Índice en la clave de fecha (para filtrado por tiempo)
CREATE INDEX idx_hechos_fecha_key ON hechos_partidas_venta (fecha_key);

-- Índice en la clave de cliente (para unir con Dim_Clientes)
CREATE INDEX idx_hechos_cliente_key ON hechos_partidas_venta (cliente_key);

-- Índice en la clave de producto (para unir con Dim_Productos)
CREATE INDEX idx_hechos_producto_key ON hechos_partidas_venta (producto_key);

-- Índice en la clave de pedido (para unir con Dim_Pedidos)
CREATE INDEX idx_hechos_pedido_key ON hechos_partidas_venta (pedido_key);


-- -----------------------------------------------------------
-- ÍNDICES PARA DIMENSIONES (Para búsquedas rápidas)
-- -----------------------------------------------------------
-- Índice para buscar clientes por tipo
CREATE INDEX idx_clientes_tipo ON clientes (tipo_cliente);

-- Índice para buscar productos por categoría
CREATE INDEX idx_productos_categoria ON productos (categoria);

-- Índice para buscar inventario por estado (para el dashboard de alertas)
CREATE INDEX idx_inventario_estado ON inventario (estado_stock);