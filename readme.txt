AutoReports
├── config/
│   └── database.json         # Configuración de conexiones a BD (Host, Puerto, BD, Referencia de Password)
├── queries/
│   └── Consultas.sql         # Consultas SQL para reportes.
├── src/
│   ├── db_connection.py      # Módulo para la conexión SQLAlchemy y ejecución de Query.
│   ├── exporter.py           # Módulo para la Exportación y ajuste automático de columnas en Excel.
│   ├── runner.py             # Lógica principal, gestiona la selección de reportes/servidores y el bucle TQDM.
│   └── utils.py              # Funciones auxiliares (Mapeo de reportes y carga de archivos SQL).
├── main.py                   # Punto de entrada de la aplicación.
├── .env                      # **IMPORTANTE**: Contiene el usuario y las contraseñas privadas.
└── README.md                 # Documentación del proyecto.