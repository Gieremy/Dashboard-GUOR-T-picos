#!/bin/bash

# Script para iniciar la aplicación con Docker Compose

echo "🚀 Iniciando GUOR Analytics Dashboard con Docker..."

# Verificar que el archivo .env existe
if [ ! -f .env ]; then
    echo "❌ ERROR: El archivo .env no existe."
    echo "Por favor, crea el archivo .env con tus credenciales."
    exit 1
fi

# Construir y ejecutar los servicios
docker-compose up --build

# Al finalizar, mostrar mensaje
echo ""
echo "✅ Dashboard disponible en: http://localhost:8501"
