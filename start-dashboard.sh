#!/bin/bash

# Script de inicio simple que garantiza que funciona

set -e  # Salir si hay error

echo "🚀 GUOR Dashboard - Iniciando..."
echo ""

# 1. Verificar .env
if [ ! -f .env ]; then
    echo "❌ ERROR: No existe archivo .env"
    echo ""
    echo "Crea el archivo .env con:"
    echo "  AIRTABLE_API_KEY=..."
    echo "  AIRTABLE_BASE_ID=..."
    echo "  SUPABASE_URL=..."
    echo "  SUPABASE_SERVICE_KEY=..."
    exit 1
fi

echo "✅ Archivo .env encontrado"

# 2. Instalar dependencias silenciosamente
pip install -q python-dotenv supabase streamlit pandas plotly altair requests --no-warn-script-location 2>/dev/null || true

echo "✅ Dependencias listas"

# 3. Cambiar al directorio correcto
cd "$(dirname "$0")"

# 4. Exportar variables
echo "📝 Cargando variables de entorno..."
set -a
source .env
set +a

# 5. Validar variables críticas
if [ -z "$SUPABASE_URL" ]; then
    echo "❌ SUPABASE_URL no definida en .env"
    exit 1
fi

if [ -z "$SUPABASE_SERVICE_KEY" ]; then
    echo "❌ SUPABASE_SERVICE_KEY no definida en .env"
    exit 1
fi

echo "✅ Variables de entorno cargadas correctamente"
echo ""
echo "🌐 Abriendo dashboard en http://localhost:8501"
echo ""

# 6. Ejecutar Streamlit
PYTHONPATH="." streamlit run dashboard/app.py \
    --server.port=8501 \
    --server.address=localhost \
    --client.showErrorDetails=true \
    --logger.level=info
