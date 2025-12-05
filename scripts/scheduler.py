# scripts/scheduler.py
import schedule
import time
from scripts.pipeline import run_etl_pipeline 

def main():
    """Configura y ejecuta el planificador ETL."""
    print("🚀 Iniciando el Scheduler ETL...")
    
    # ----------------------------------------------------
    # CONFIGURACIÓN DE LA FRECUENCIA DE EJECUCIÓN
    # ----------------------------------------------------
    # Programa el pipeline para ejecutarse cada 4 horas
    schedule.every(4).hours.do(run_etl_pipeline)
    
    # O si quieres probar que se ejecute cada minuto:
    # schedule.every(1).minutes.do(run_etl_pipeline)
    
    # Ejecuta el pipeline inmediatamente al iniciar
    print("Ejecutando ETL inmediatamente para iniciar el Dashboard...")
    run_etl_pipeline()

    # ----------------------------------------------------
    # CICLO PRINCIPAL DEL SCHEDULER
    # ----------------------------------------------------
    while True:
        schedule.run_pending()
        time.sleep(1) # Pausa de 1 segundo para no consumir mucho CPU

if __name__ == "__main__":
    main()