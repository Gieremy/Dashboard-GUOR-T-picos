# ✅ Correcciones Realizadas al Dashboard GUOR

## Resumen de Cambios

Se han corregido y mejorado varios aspectos del proyecto para que funcione correctamente con Docker Compose y ejecución local.

### 1. **docker-compose.yml** - Configuración actualizada
✅ **Cambios:**
- Agregado comando explícito para el servicio `dashboard`: `streamlit run dashboard/app.py --server.port=8501 --server.address=0.0.0.0`
- Agregadas todas las variables de entorno necesarias al servicio `etl-service`:
  - `AIRTABLE_TABLE_CLIENTES`
  - `AIRTABLE_TABLE_PRODUCTOS`
  - `AIRTABLE_TABLE_INVENTARIO`
  - `AIRTABLE_TABLE_PEDIDOS`
  - `AIRTABLE_TABLE_PARTIDAS`
  - `SUPABASE_URL` y `SUPABASE_SERVICE_KEY`
- Agregada configuración de puertos y red adecuada

### 2. **dashboard/app.py** - Manejo robusto de errores
✅ **Cambios:**
- Agregada validación de conexión a Supabase con mensajes de error claros
- Implementada mejor gestión de excepciones en `fetch_kpis()` y `fetch_data()`
- Agregadas verificaciones de datos vacíos antes de procesar
- Mensajes informativos más claros para el usuario
- Importes corregidos con `sys.path` para evitar problemas de ruta
- Mejor manejo de datos faltantes en gráficos

### 3. **Scripts de ejecución creados**
✅ **Archivos nuevos:**

#### `run.sh` - Script de ejecución local
- Verifica la existencia de `.env`
- Instala dependencias automáticamente
- Carga variables de entorno
- Inicia Streamlit en puerto 8501

#### `check.sh` - Script de diagnóstico
- Verifica Python instalado
- Comprueba archivo `.env` y sus variables
- Verifica estructura del proyecto
- Prueba dependencias instaladas
- Intenta conectar a Supabase
- Proporciona resumen y próximos pasos

#### `start.sh` - Script para Docker Compose
- Verifica `.env` antes de iniciar
- Ejecuta `docker-compose up --build`

### 4. **Configuración de Streamlit**
✅ **Archivo nuevo: `.streamlit/config.toml`**
- Configuración de colores y tema
- Configuración de puerto y servidor
- Configuración de logging

### 5. **Documentación mejorada**
✅ **Archivos actualizados:**

#### `README.md`
- Actualizado con instrucciones claras de instalación
- Instrucciones para ejecución local y con Docker
- Información sobre Airtable (no SmartSuite)
- URLs correctas para acceder al dashboard

#### `SETUP.md` (Nuevo)
- Guía paso a paso para configuración
- Solución de problemas comunes
- Información sobre variables de entorno
- Notas de seguridad y desarrollo

## Cómo usar el Dashboard

### Opción 1: Ejecución Local (Recomendado)
```bash
# Navegar al directorio
cd /workspaces/Dashboard-GUOR-T-picos

# Ejecutar script de diagnóstico (opcional)
bash check.sh

# Iniciar el dashboard
bash run.sh
```

**Resultado:** Dashboard disponible en `http://localhost:8501`

### Opción 2: Docker Compose
```bash
# Construir e iniciar servicios
docker-compose up --build

# El dashboard estará en http://localhost:8501
# El ETL se ejecutará automáticamente
```

## Variables de Entorno Requeridas

El archivo `.env` debe contener:

```env
# Airtable
AIRTABLE_API_KEY=patxzOFszr5tvKpuO...
AIRTABLE_BASE_ID=appdLeIS4UjiM6pcS

# Airtable - Nombres de Tablas
AIRTABLE_TABLE_CLIENTES=Contactos y Clientes
AIRTABLE_TABLE_PRODUCTOS=Gestión de Productos y Diseño
AIRTABLE_TABLE_INVENTARIO=Inventario y Materiales
AIRTABLE_TABLE_PEDIDOS=Órdenes de Pedido y Ventas
AIRTABLE_TABLE_PARTIDAS=Partidas de Pedido

# Supabase
SUPABASE_URL=https://hmbreqrspsrwrktdsgtk.supabase.co
SUPABASE_KEY=eyJhbGciOiJIUzI1NiIs...
SUPABASE_SERVICE_KEY=eyJhbGciOiJIUzI1NiIs...

# Base de Datos
DB_HOST=aws-1-us-east-2.pooler.supabase.com
DB_PORT=6543
DB_NAME=postgres
DB_USER=postgres.hmbreqrspprwrktsdgthk
DB_PASSWORD=Sistema-GUOR-26
```

## Verificación Final

Para verificar que todo está funcionando:

1. **Ejecuta el diagnóstico:**
   ```bash
   bash check.sh
   ```

2. **Inicia el dashboard:**
   ```bash
   bash run.sh
   ```

3. **Abre en el navegador:**
   ```
   http://localhost:8501
   ```

4. **Deberías ver:**
   - ✅ Título: "🏭 Modas y Estilos GUOR - Dashboard Analítico"
   - ✅ Mensaje: "✅ Conexión a Supabase establecida"
   - ✅ KPIs de ventas (aunque sean 0 inicialmente)
   - ℹ️ Mensaje sobre datos pendientes del ETL

## Próximos Pasos

1. **Sincronizar datos desde Airtable:**
   ```bash
   python scripts/pipeline.py
   ```

2. **Configurar scheduler automático** (en Dockerfile/Docker Compose)

3. **Crear más visualizaciones** en `dashboard/pages/`

## Notas Importantes

⚠️ **SEGURIDAD:** 
- Nunca commits `.env` al repositorio
- Use `.env.example` como plantilla pública

📊 **DATOS:**
- El dashboard sincroniza cada hora (configurable)
- Para ver datos, primero ejecuta el pipeline ETL

🔧 **DESARROLLO:**
- Streamlit recarga automáticamente al editar
- Usa `streamlit run dashboard/app.py --logger.level=debug` para más detalles

## Soporte

Si encuentras problemas:

1. Ejecuta `bash check.sh` para diagnóstico
2. Verifica los logs de Docker: `docker-compose logs`
3. Revisa las variables de entorno en `.env`
4. Consulta `SETUP.md` para solución de problemas
