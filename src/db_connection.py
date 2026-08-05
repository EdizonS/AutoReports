import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError
import os
from dotenv import load_dotenv

# Cargamos las variables de entorno al importar el módulo
load_dotenv()

# --- Función Principal ---

def fetch_data_from_db(config_server, sql_query: str): # <--- 1. La query ahora es un argumento OBLIGATORIO
    """
    Establece la conexión y extrae los datos a un DataFrame usando SQLAlchemy y Pandas.
    Args:
        config_server (dict): Diccionario con 'host', 'database' y 'password_ref'.
        sql_query (str): La consulta SQL ya cargada y lista para ejecutarse.
    Returns:
        pd.DataFrame o None: El DataFrame con los resultados.
    """
    
    # Leemos las credenciales de .env
    user = os.getenv("DB_USER") # Usuario único
    pass_ref = config_server.get("password") 
    password = os.getenv(pass_ref)
    
    # Verificación del query
    if not sql_query:
        print(f"ERROR: La consulta SQL está vacía para el servidor {config_server.get('name')}.")
        return None
    
    if not user or not password:
        print(f"ERROR: Credenciales incompletas para el servidor {config_server.get('name')}.")
        return None

    # Leemos el puerto desde la configuración, con valor por defecto 3306 para mitigar errores
    port = config_server.get("port", 3306)

    # Creamos la cadena de conexión
    connection_string = (
        f"mysql+pymysql://{user}:{password}@"
        f"{config_server['host']}:{port}/{config_server['database']}"
    )
    
    print(f"Conectando a {config_server.get('name')} ({config_server['host']}:{port})...")
    
    try:
        # Crear el motor de conexión
        engine = create_engine(connection_string)
        
        # Pandas ejecuta el query y devuelve un DataFrame automáticamente.
        df = pd.read_sql(sql_query, engine)
        
        print(f"Extracción exitosa. Filas obtenidas {config_server.get('name')}: {len(df)}")
        return df
        
    except SQLAlchemyError as e:
        # Captura errores específicos de conexión y ejecución de SQL
        print(f"ERROR de BD/SQLAlchemy en {config_server.get('name')}: {e}")
        return None
    except Exception as e:
        print(f"ERROR inesperado en {config_server.get('name')}: {e}")
        return None