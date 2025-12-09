Estructura del codigo
config/
│   └── database.json         # Configuración de conexiones a BD
├── queries/
│   └── ArchivoConsultas.sql         # Query principal del informe
├── src/
│   ├── db_connection.py      # Conexión y ejecución de query
│   ├── exporter.py           # Exportación a Excel
│   ├── runner.py             # Lógica principal del flujo
│   └── utils.py              # Funciones auxiliares
├── main.py                   # Punto de entrada
├── README.md                 # Documentación del proyecto
└── .env                      # Datos de conexión para cada servidor BD 