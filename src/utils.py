import os

# Relaciona el ID del menú con el nombre y la consulta predeterminada de cada reporte.
# El campo "queries" permite definir consultas alternativas para motores específicos.
REPORT_MAP = {
    "1": {"name": "Enrolados", "file": "Enrolados.sql"},
    "2": {
        "name": "Biometricos",
        "file": "Biometricos.sql",
        "queries": {"sqlserver": "Biometricos_SQLServer.sql"},
    },
    "3": {"name": "MenoresNomina", "file": "Menores.sql"},
    "4": {"name": "Ope-soporte-justificacion", "file": "Op_HE_Doc.sql"},
    "5": {"name": "FuncionariosActivos", "file": "FuncionariosActiv.sql"},
    "6": {"name": "OperadoresFuncionarios", "file": "OperadoresYFunc.sql"}
}

def get_report_map():
    """Devuelve el catálogo de reportes disponibles para mostrarlos en el menú."""
    return REPORT_MAP


def get_database_type(config_server):
    """Obtiene el motor de la conexión; si no se indica, asume MySQL."""
    return (config_server.get("type") or "mysql").strip().lower()


def get_supported_database_types(report_id):
    """Devuelve los motores que tienen una consulta definida para el reporte."""
    report_info = REPORT_MAP.get(report_id)
    if not report_info:
        return set()
    # MySQL usa el archivo principal; los demás motores se declaran en "queries".
    return {"mysql", *report_info.get("queries", {}).keys()}


def load_sql_query(report_id, database_type="mysql"):
    """Lee la consulta del reporte para el motor indicado; devuelve None si no puede cargarla."""
    report_info = REPORT_MAP.get(report_id)
    if not report_info:
        print(f"Error: ID de reporte '{report_id}' no encontrado.")
        return None

    # Selecciona la consulta específica del motor o, para MySQL, la predeterminada.
    query_file = report_info.get("queries", {}).get(database_type)
    if database_type == "mysql":
        query_file = report_info["file"]
    elif not query_file:
        print(f"Error: No hay consulta para el motor '{database_type}' en el reporte '{report_info['name']}'.")
        return None

    path = os.path.join("queries", query_file)

    try:
        with open(path, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        print(f"Error: Archivo de consulta SQL no encontrado en {path}")
        return None
    except Exception as e:
        print(f"Error al leer el archivo SQL: {e}")
        return None