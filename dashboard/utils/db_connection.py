# dashboard/utils/db_connection.py
import os
from supabase import create_client, Client

def get_supabase_client() -> Client:
    """Inicializa y retorna el cliente de Supabase."""
    
    # Es crucial usar la SERVICE_ROLE KEY para evitar RLS (Row Level Security) 
    # en la aplicación si aún no configuraste las políticas RLS.
    # Estas variables deben cargarse desde tu .env o secrets de Streamlit/CodeSpaces.
    
    url: str = os.getenv("SUPABASE_URL")
    key: str = os.getenv("SUPABASE_SERVICE_KEY") 
    
    # Fallback si no está en el entorno (solo para testing local si es necesario)
    if not url or not key:
        print("¡ADVERTENCIA! SUPABASE_URL o SUPABASE_SERVICE_KEY no encontrados en el entorno.")
        # Aquí puedes poner valores de prueba si es necesario, pero es mejor usar os.getenv
        # Asegúrate de cargar las variables de entorno si ejecutas esto localmente.

    return create_client(url, key)