#!/bin/bash

# GUÍA RÁPIDA DE INICIO
# ====================

clear

echo "╔════════════════════════════════════════════════════════════════════╗"
echo "║                                                                    ║"
echo "║     🏭 GUOR Analytics Dashboard - Guía Rápida de Inicio           ║"
echo "║                                                                    ║"
echo "╚════════════════════════════════════════════════════════════════════╝"
echo ""

echo "📋 Paso 1: Verificar requisitos"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Requisitos mínimos:"
echo "  ✓ Python 3.11+"
echo "  ✓ pip (gestor de paquetes)"
echo "  ✓ Archivo .env con credenciales"
echo ""

echo "¿Ya tienes Python 3.11+? (s/n)"
read -r PYTHON_CHECK

if [ "$PYTHON_CHECK" != "s" ]; then
    echo "❌ Por favor, instala Python 3.11+ primero"
    echo "   Descárgalo desde: https://www.python.org/"
    exit 1
fi

echo "✅ Verificación completada"
echo ""

echo "📋 Paso 2: Verificar archivo .env"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

if [ ! -f .env ]; then
    echo "⚠️  Archivo .env no encontrado"
    echo ""
    echo "¿Deseas crear uno desde .env.example? (s/n)"
    read -r CREATE_ENV
    
    if [ "$CREATE_ENV" = "s" ]; then
        cp .env.example .env
        echo "✅ Archivo .env creado"
        echo "⚠️  IMPORTANTE: Edita .env y completa tus credenciales:"
        echo "   - AIRTABLE_API_KEY"
        echo "   - AIRTABLE_BASE_ID"
        echo "   - SUPABASE_URL"
        echo "   - SUPABASE_SERVICE_KEY"
        echo "   - Credenciales de BD"
        echo ""
        echo "Abre .env en tu editor y completa los datos"
        exit 0
    else
        echo "❌ No se puede continuar sin .env"
        exit 1
    fi
else
    echo "✅ Archivo .env encontrado"
fi

echo ""

echo "📋 Paso 3: Diagnosticar configuración"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Ejecutando diagnóstico..."
echo ""

bash check.sh

echo ""
echo "📋 Paso 4: Iniciar Dashboard"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "¿Deseas iniciar el Dashboard ahora? (s/n)"
read -r START_DASHBOARD

if [ "$START_DASHBOARD" = "s" ]; then
    echo ""
    echo "🚀 Iniciando Dashboard..."
    echo ""
    bash run.sh
else
    echo ""
    echo "⏸️  Para iniciar después, ejecuta:"
    echo "   bash run.sh"
    echo ""
    echo "📊 El dashboard estará en: http://localhost:8501"
fi
