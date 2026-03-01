from src.runner import run_report_generation
from src.OperadoresBloqueos import ejecutar_reporte_cruzado

def main():
    while True:
        print("\n" + "="*40)
        print("   MENÚ DE HERRAMIENTA DE REPORTES")
        print("="*40)
        print("[1] Reportes Estándar (Individuales por Pagaduría)")
        print("[2] Reporte Especial: Control de Bloqueos (Cruce de BDs)")
        # [3] Espacio para futuro reporte especial
        print("[0] Salir")
        
        op = input("\nSeleccione opción: ")
        
        if op == "1":
            run_report_generation() # Lógica existente [cite: 4, 6]
        elif op == "2":
            ejecutar_reporte_cruzado() # Nueva lógica personalizada
        elif op == "0":
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    main()