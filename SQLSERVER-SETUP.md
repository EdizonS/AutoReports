# Configuración de SQL Server con Microsoft Entra MFA

Los servidores existentes sin la propiedad `type` continúan conectándose a MySQL y usando `DB_USER` y la referencia de contraseña definida en `.env`. Para agregar un servidor SQL Server, añade una entrada independiente al arreglo de `config/database.json`:

```json
{
  "name": "SQL Server xxxx",
  "type": "sqlserver",
  "host": "xxxx.windows.net",
  "port": xxxx,
  "database": "<nombre de la base de datos>",
  "driver": "ODBC Driver 18 for SQL Server",
  "authentication": "ActiveDirectoryInteractive"
}
```

Si todas las cuentas usan la misma cuenta, configura `SQLSERVER_USER=<usuario de Microsoft Entra>` en el archivo `.env`, o agrega `"username"` a cada entrada. Se requiere un usuario para que SQLAlchemy no intente usar autenticación integrada de Windows. La conexión solicita la autenticación interactiva de Microsoft Entra, incluida MFA; no se guarda una contraseña SQL en la configuración.

Instala el paquete Python del proyecto y el **Microsoft ODBC Driver 18 for SQL Server** en el equipo que ejecuta la herramienta. El controlador ODBC es un requisito del sistema y no se instala con `pip`. Para instalar el driver de Python junto con las dependencias actuales:

```powershell
pip install -r requirements.txt -r requirements-sqlserver.txt
```

La selección de servidores muestra juntos MySQL y SQL Server cuando el reporte tiene una consulta para ambos motores. Una cuenta usa `queries/xxxx.sql` para MySQL y `queries/xxxx_SQLServer.sql` para SQL Server. Para los hosts con otro sufijo `xxxx.windows.net`, la aplicación conserva ese host al conectar para usar la ruta de red privada y valida el certificado TLS contra el FQDN canónico `.database.windows.net`. No se desactiva la validación del certificado. Los demás reportes siguen disponibles para MySQL.
