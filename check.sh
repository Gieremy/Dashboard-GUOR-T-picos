#!/bin/bash

# Script de verificación y diagnóstico

echo "🔍 Verificando configuración del Dashboard GUOR..."
echo ""

# 1. Verificar Python
echo "1️⃣  Verificando Python..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    echo "✅ Python instalado: $PYTHON_VERSION"
else
    echo "❌ Python no está instalado"
    exit 1
fi

# 2. Verificar archivo .env
echo ""
echo "2️⃣  Verificando archivo .env..."
if [ -f .env ]; then
    echo "✅ Archivo .env encontrado"
    # Verificar variables esenciales
    if grep -q "AIRTABLE_API_KEY" .env; then
        echo "   ✅ AIRTABLE_API_KEY configurada"
    else
        echo "   ❌ AIRTABLE_API_KEY NO configurada"
    fi
    
    if grep -q "SUPABASE_URL" .env; then
        echo "   ✅ SUPABASE_URL configurada"
    else
        echo "   ❌ SUPABASE_URL NO configurada"
    fi
    
    if grep -q "DB_HOST" .env; then
        echo "   ✅ DB_HOST configurada"
    else
        echo "   ❌ DB_HOST NO configurada"
    fi
else
    echo "❌ Archivo .env NO encontrado"
    echo "   Por favor, crea el archivo .env con tus credenciales"
fi

# 3. Verificar estructura del proyecto
echo ""
echo "3️⃣  Verificando estructura del proyecto..."
MISSING=0

if [ -d "dashboard" ]; then
    echo "✅ Carpeta 'dashboard' existe"
else
    echo "❌ Carpeta 'dashboard' NO existe"
    MISSING=1
fi

if [ -f "dashboard/app.py" ]; then
    echo "✅ Archivo 'dashboard/app.py' existe"
else
    echo "❌ Archivo 'dashboard/app.py' NO existe"
    MISSING=1
fi

if [ -f "requirements.txt" ]; then
    echo "✅ Archivo 'requirements.txt' existe"
else
    echo "❌ Archivo 'requirements.txt' NO existe"
    MISSING=1
fi

# 4. Verificar dependencias instaladas
echo ""
echo "4️⃣  Verificando dependencias Python..."
if python3 -c "import streamlit" 2>/dev/null; then
    echo "✅ Streamlit instalado"
else
    echo "❌ Streamlit NO instalado"
    echo "   Ejecuta: pip install -r requirements.txt"
fi

if python3 -c "import supabase" 2>/dev/null; then
    echo "✅ Supabase client instalado"
else
    echo "❌ Supabase client NO instalado"
    echo "   Ejecuta: pip install -r requirements.txt"
fi

if python3 -c "import pandas" 2>/dev/null; then
    echo "✅ Pandas instalado"
else
    echo "❌ Pandas NO instalado"
    echo "   Ejecuta: pip install -r requirements.txt"
fi

# 5. Prueba de conexión a Supabase
echo ""
echo "5️⃣  Probando conexión a Supabase..."
export $(cat .env | grep -v '#' | xargs)

python3 << 'EOF'
import os
from dashboard.utils.db_connection import get_supabase_client

try:
    client = get_supabase_client()
    print("✅ Conexión a Supabase exitosa")
except Exception as e:
    print(f"❌ Error de conexión: {e}")
EOF

# Resumen
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "📋 RESUMEN"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

if [ $MISSING -eq 0 ]; then
    echo "✅ Todo parece estar en orden"
    echo ""
    echo "Para iniciar el dashboard, ejecuta:"
    echo "  bash run.sh"
    echo "  O: streamlit run dashboard/app.py"
else
    echo "❌ Hay problemas en la configuración"
    echo "   Por favor, revisa los errores marcados arriba"
fi

echo ""
