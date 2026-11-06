import json
# Importamos la librería tqdm para la barra de progreso
from tqdm import tqdm
from .db_connection import fetch_data_from_db
from .exporter import exportarExcel
from .utils import (
    get_database_type,
    get_report_map,
    get_supported_database_types,
    load_sql_query,
)

# Función para selección del reporte:
def get_user_report_selection():
    """Muestra los reportes disponibles y solicita la selección por ID."""
    report_map = get_report_map()

    print("===========================================")
    print(" REPORTES DISPONIBLES: ")
    print("===========================================")
    
    for r_id, info in report_map.items():
        print(f"[{r_id}] {info['name']}")
    
    print("-------------------------------------------")
    
    while True:
        report_id = input("Ingrese el ID del reporte a generar: ").strip()
        if report_id in report_map:
            return report_id, report_map[report_id]['name']
        else:
            print("ID de reporte inválido. Intente de nuevo.")

# Funcion para seleccionar n pagadurias
def get_user_server_selection(servers_config, report_id):
    """
    Muestra las pagadurias disponibles y solicita al usuario seleccionar por ID.
    Valida que al menos se seleccione un ID.
    """
    supported_types = get_supported_database_types(report_id)
    report_servers = [
        config for config in servers_config
        if get_database_type(config) in supported_types
    ]
    available_servers = {i + 1: config for i, config in enumerate(report_servers)}

    print("===========================================")
    print(" PAGADURIAS DISPONIBLES PARA EL REPORTE: ")
    print("===========================================")

    if not available_servers:
        print("No hay servidores configurados con una consulta disponible para este reporte.")
        return []
    
    # Lista los servidores con su ID (1, 2, 3...)
    for server_id, config in available_servers.items():
        print(f"[{server_id}] {config.get('name')} ({config.get('database')})")

    print("-------------------------------------------")

    while True:
        # Solicitar la entrada al usuario
        selection_input = input(
            "Ingrese los IDs de las pagadurias a consultar (ej: 1, 3, 5): "
        )
        
        # Limpiamos y convertimos a lista de IDs enteros
        try:
            # Eliminar espacios, dividir por coma y convertir a entero
            selected_ids = [int(id_str.strip()) for id_str in selection_input.split(',')]
        except ValueError:
            print(" Entrada inválida. Por favor, use números separados por comas.")
            continue
        
        # Validación 1: Mínimo una pagaduria seleccionado
        if not selected_ids:
            print("Debe seleccionar al menos una pagaduria.")
            continue
            
        # Validación 2: IDs válidos
        valid_selections = []
        for s_id in selected_ids:
            if s_id in available_servers:
                # Si el ID es válido, agregamos la configuración completa
                valid_selections.append(available_servers[s_id])
            else:
                print(f"Advertencia: El ID '{s_id}' no es válido y será ignorado.")

        if valid_selections:
            print(f"Procesando {len(valid_selections)} pagaduria(s) seleccionada(s).")
            return valid_selections
        else:
            print("No se seleccionó ningúna pagaduria válida.")

# Cargamos la configuración de los servidores desde el archivo JSON
def load_database_config(path='config/database.json'):
    # ... (Esta función se mantiene igual, lee el JSON) ...
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: Archivo de configuración no encontrado en {path}")
        return []
    except json.JSONDecodeError:
        print("Error: Formato JSON inválido en el archivo de configuración.")
        return []

def run_report_generation():
    """
    Función principal que ejecuta el flujo completo del reporte,
    gestionando la interacción con el usuario.
    """
    # SELECCIÓN DEL REPORTE
    report_id, report_name = get_user_report_selection()
    if not report_id: return

    print("--- INICIANDO GENERACIÓN DE REPORTE ---")
    
    # Cargar la configuración de TODOS los servidores
    all_servers_config = load_database_config()
    if not all_servers_config:
        print("Proceso detenido. No se encontró configuración válida.")
        return

    # Obtener la selección del usuario
    servers_config_to_run = get_user_server_selection(all_servers_config, report_id)
    
    if not servers_config_to_run:
        print("Proceso cancelado por falta de selección válida.")
        return

    report_dataframes = {}
        
    # Hay que iterar sobre la selección del usuario con la barra de progreso (tqdm)
    # servers_config_to_run contiene solo las configuraciones seleccionadas.
    load_bar = tqdm(servers_config_to_run, total=len(servers_config_to_run), desc="Procesando Pagadurías")
    for config in load_bar: # Iteramos sobre la instancia 'load_bar'
        server_name = config.get("name", "SERVIDOR_DESCONOCIDO")
        # Ahora llamamos a set_postfix_str() en la instancia 'load_bar' (objeto de la barra)
        load_bar.set_postfix_str(f"Conectando a {server_name}")
        # Llamamos a la función de conexión:
        database_type = get_database_type(config)
        sql_query = load_sql_query(report_id, database_type)
        if not sql_query:
            continue
        df = fetch_data_from_db(config, sql_query)
        # Almacenar el resultado 
        if df is not None:
            report_dataframes[server_name] = df
        
        load_bar.set_postfix_str("Finalizado.")

    if not report_dataframes:
        print("\n No se pudieron obtener datos de ningúna pagaduria. Proceso finalizado.")
        return

    print("\n Extracción de todos los datos completada.")
    print("\nRegistros obtenidos por pagaduría:")
    for server_name, dataframe in report_dataframes.items():
        print(f"{server_name}: {len(dataframe)}")

    # Usamos el nombre del reporte en el archivo de salida
    exportarExcel(report_dataframes, filename=f"{report_name}.xlsx")