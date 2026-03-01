import os
# Diccionario de mapeo de reportes.
REPORT_MAP = {
    "1": {"name": "Enrolados", "file": "Enrolados.sql"},
    "2": {"name": "Biometricos", "file": "Biometricos.sql"},
    "3": {"name": "Ope-soporte-justificacion", "file": "Op_HE_Doc.sql"},
    "4": {"name": "FuncionariosActivos", "file": "FuncionariosActiv.sql"},
    "5": {"name": "OperadoresFuncionarios", "file": "OperadoresYFunc.sql"}
}

# Función para listar el diccionario de mapeo de reportes.
def get_report_map():
    return REPORT_MAP

def load_sql_query(report_id):
    """
    Carga el contenido de un archivo SQL desde la ruta especificada de acuerdo al ID del reporte.
    Args:
        path (str): Ruta al archivo SQL (por defecto 'queries/Enrolados.sql').
    Returns:
        str o None: El contenido de la consulta SQL o None si hay error.
    """
    report_info = REPORT_MAP.get(report_id)
    if not report_info:
        print(f"Error: ID de reporte '{report_id}' no encontrado.")
        return None

    # Construye la ruta al archivo
    path = os.path.join('queries', report_info['file'])

    try:
        with open(path, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        print(f"Error: Archivo de consulta SQL no encontrado en {path}")
        return None
    except Exception as e:
        print(f"Error al leer el archivo SQL: {e}")
        return None