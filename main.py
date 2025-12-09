from src.runner import run_report_generation

if __name__ == "__main__":
    
    print("--- INICIANDO PROCESO DE REPORTE ---")
    
    # Llamamos al runner sin argumentos. El runner se encargará de pedir los datos.
    run_report_generation()
    
    print("--- PROCESO COMPLETADO ---")