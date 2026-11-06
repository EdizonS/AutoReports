import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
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
    
    # Verificación del query
    if not sql_query:
        print(f"ERROR: La consulta SQL está vacía para el servidor {config_server.get('name')}.")
        return None

    database_type = (config_server.get("type") or "mysql").strip().lower()
    server_name = config_server.get("name", "SERVIDOR_DESCONOCIDO")
    connection_host = config_server.get("host")

    try:
        if database_type == "mysql":
            user = os.getenv("DB_USER")
            password_ref = config_server.get("password")
            password = os.getenv(password_ref) if password_ref else None
            if not user or not password:
                print(f"ERROR: Credenciales incompletas para el servidor {server_name}.")
                return None

            port = config_server.get("port", 3306)
            connection_string = (
                f"mysql+pymysql://{user}:{password}@"
                f"{config_server['host']}:{port}/{config_server['database']}"
            )
            engine = create_engine(connection_string)
        elif database_type == "sqlserver":
            host = connection_host
            database = config_server.get("database")
            if not host or not database:
                print(f"ERROR: Host o base de datos no configurados para {server_name}.")
                return None

            port = config_server.get("port", 1433)
            username = config_server.get("username") or os.getenv("SQLSERVER_USER")
            if not username:
                print(f"ERROR: SQLSERVER_USER no está configurado para {server_name}.")
                return None

            certificate_host = config_server.get("hostname_in_certificate")
            if not certificate_host:
                certificate_host = host
                private_suffixes = (
                    ".privatelink.database.windows.net",
                    ".private.database.windows.net",
                )
                for suffix in private_suffixes:
                    if host.lower().endswith(suffix):
                        certificate_host = (
                            host[:-len(suffix)] + ".database.windows.net"
                        )
                        break

            query = {
                "driver": config_server.get("driver", "ODBC Driver 18 for SQL Server"),
                "Authentication": config_server.get(
                    "authentication", "ActiveDirectoryInteractive"
                ),
                "Encrypt": "yes",
                "TrustServerCertificate": "no",
                "HostnameInCertificate": certificate_host,
            }

            connection_url = URL.create(
                "mssql+pyodbc",
                host=connection_host,
                port=port,
                database=database,
                username=username,
                query=query,
            )
            engine = create_engine(connection_url)
        else:
            print(f"ERROR: Tipo de base de datos '{database_type}' no soportado para {server_name}.")
            return None

        print(f"Conectando a {server_name} ({connection_host}:{port})...")
        with engine.connect() as connection:
            df = pd.read_sql(sql_query, connection)

        print(f"Extracción exitosa. Filas obtenidas {server_name}: {len(df)}")
        return df
    except (SQLAlchemyError, ImportError) as e:
        print(f"ERROR de BD en {server_name}: {e}")
        return None
    except Exception as e:
        print(f"ERROR inesperado en {server_name}: {e}")
        return None
    finally:
        if "engine" in locals():
            engine.dispose()