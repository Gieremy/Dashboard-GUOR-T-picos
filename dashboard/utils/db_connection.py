# dashboard/utils/db_connection.py
import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from supabase import create_client

# Cargar variables de entorno desde .env
env_path = Path(__file__).parent.parent.parent / ".env"
if env_path.exists():
    load_dotenv(env_path)
else:
    # Intentar cargar desde el directorio actual
    load_dotenv()

def get_supabase_client():
    """Inicializa y retorna el cliente de Supabase."""
    
    # Es crucial usar la SERVICE_ROLE KEY para evitar RLS (Row Level Security) 
    # en la aplicación si aún no configuraste las políticas RLS.
    # Estas variables deben cargarse desde tu .env o secrets de Streamlit/CodeSpaces.
    
    url: str = os.getenv("SUPABASE_URL")
    key: str = os.getenv("SUPABASE_SERVICE_KEY") 
    
    # Validación de variables requeridas
    if not url:
        raise ValueError(
            "❌ SUPABASE_URL no está configurada. "
            "Verifica que el archivo .env existe y contiene SUPABASE_URL"
        )
    
    if not key:
        raise ValueError(
            "❌ SUPABASE_SERVICE_KEY no está configurada. "
            "Verifica que el archivo .env contiene SUPABASE_SERVICE_KEY"
        )
    
    try:
        # Crear cliente sin parámetros adicionales que causaban error
        client = create_client(url, key)
        return client
    except Exception as e:
        raise Exception(f"Error al conectar a Supabase: {str(e)}")