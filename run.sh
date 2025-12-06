#!/bin/bash

# Script para iniciar la aplicación localmente (sin Docker)

echo "🚀 Iniciando GUOR Analytics Dashboard..."
echo ""

# Verificar que el archivo .env existe
if [ ! -f .env ]; then
    echo "❌ ERROR: El archivo .env no existe."
    echo "Por favor, crea el archivo .env con tus credenciales."
    echo ""
    echo "Puedes copiar desde .env.example:"
    echo "  cp .env.example .env"
    exit 1
fi

# Instalar dependencias si es necesario
echo "📦 Verificando dependencias..."
pip install -q -r requirements.txt 2>/dev/null

# Cargar variables de entorno explícitamente
echo "📝 Cargando variables de entorno desde .env..."
export $(cat .env | grep -v '#' | xargs)

# Verificar variables críticas
if [ -z "$SUPABASE_URL" ]; then
    echo "❌ ERROR: SUPABASE_URL no configurada en .env"
    exit 1
fi

if [ -z "$SUPABASE_SERVICE_KEY" ]; then
    echo "❌ ERROR: SUPABASE_SERVICE_KEY no configurada en .env"
    exit 1
fi

echo "✅ Variables de entorno cargadas"
echo ""

# Iniciar el dashboard
echo "✅ Iniciando Streamlit en puerto 8501..."
echo "🌐 Abre tu navegador en: http://localhost:8501"
echo ""

cd "$(dirname "$0")"
streamlit run dashboard/app.py --server.port=8501 --server.address=localhost
