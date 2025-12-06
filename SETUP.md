# 🚀 Guía de Ejecución del Dashboard

## Requisitos
- Python 3.11+
- pip (gestor de paquetes de Python)
- Variables de entorno configuradas en `.env`

## Opción 1: Ejecución Local (Recomendado para desarrollo)

### Paso 1: Preparar el entorno
```bash
cd /workspaces/Dashboard-GUOR-T-picos

# Crear entorno virtual
python -m venv venv

# Activar el entorno
source venv/bin/activate  # Linux/Mac
# O en Windows:
venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt
```

### Paso 2: Configurar variables de entorno
Asegúrate de que el archivo `.env` exista con las siguientes variables:
```
AIRTABLE_API_KEY=tu_clave_aqui
AIRTABLE_BASE_ID=tu_base_aqui
SUPABASE_URL=tu_url_aqui
SUPABASE_SERVICE_KEY=tu_clave_aqui
DB_HOST=tu_host_aqui
DB_PORT=5432
DB_NAME=postgres
DB_USER=tu_usuario_aqui
DB_PASSWORD=tu_contraseña_aqui
```

### Paso 3: Ejecutar el dashboard
```bash
# Opción A: Usar el script
bash run.sh

# Opción B: Directamente con streamlit
streamlit run dashboard/app.py
```

El dashboard se abrirá en: **http://localhost:8501**

## Opción 2: Con Docker Compose

### Paso 1: Construir y ejecutar
```bash
# En el directorio raíz del proyecto
docker-compose up --build
```

### Paso 2: Acceder al dashboard
- Dashboard: http://localhost:8501
- ETL: Se ejecutará automáticamente en background

## Solución de Problemas

### Error: "ModuleNotFoundError"
- Asegúrate de estar en el entorno virtual correcto
- Ejecuta: `pip install -r requirements.txt`

### Error: "SUPABASE_URL no encontrado"
- Verifica que el archivo `.env` exista
- Verifica que las variables de entorno estén correctas
- Ejecuta: `cat .env` para verificar

### Error: "No hay datos en el dashboard"
- El pipeline ETL necesita sincronizar datos desde Airtable
- Ejecuta manualmente: `python scripts/pipeline.py`
- Espera a que complete la extracción

### Puerto 8501 en uso
```bash
# Usar un puerto diferente
streamlit run dashboard/app.py --server.port 8502
```

## Archivos Clave

- `dashboard/app.py` - Aplicación principal de Streamlit
- `docker-compose.yml` - Configuración de servicios (ETL + Dashboard)
- `requirements.txt` - Dependencias de Python
- `scripts/pipeline.py` - Pipeline ETL principal
- `.env` - Variables de entorno (no compartir en Git)

## Notas Importantes

⚠️ **SEGURIDAD**: Nunca comitas el archivo `.env` al repositorio. Usa `.env.example` como plantilla.

📊 **DATOS**: El dashboard sincroniza datos cada hora. Para forzar una sincronización manual, ejecuta:
```bash
python scripts/pipeline.py
```

🔧 **DESARROLLO**: Si editas `app.py`, Streamlit recargará automáticamente la página.
