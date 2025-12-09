import pandas as pd
import os
from datetime import datetime
from openpyxl.utils import get_column_letter # <--- NUEVA LIBRERÍA

def auto_adjust_column_width(worksheet, dataframe):
    """
    Ajusta automáticamente el ancho de las columnas de una hoja de Excel
    basándose en la longitud máxima de su contenido.
    """
    # Itera sobre todas las columnas del DataFrame
    for i, col in enumerate(dataframe.columns):
        # Se necesita calcular la longitud máxima requerida (La longitud máxima de la celda va a ser + 2 de padding)
        # Se asegura que se considere la longitud del encabezado (col) o la longitud máxima de los valores.
        max_length = max(dataframe[col].astype(str).map(len).max(), len(col)) + 2 
        
        # Obtener la letra de la columna (A, B, C, ...)
        column_letter = get_column_letter(i + 1)
        
        # Establecer el ancho de la columna
        try:
            # openpyxl usa el objeto worksheet para modificar el ancho
            worksheet.column_dimensions[column_letter].width = max_length
        except Exception as e:
            # Captura errores si, por ejemplo, los datos son demasiado largos
            print(f"Advertencia: No se pudo ajustar la columna {column_letter}. Error: {e}")


def exportarExcel(dataframes_dict: dict, filename: str = "BeneficiariosEnrolados.xlsx", output_dir: str = "Reportes") -> bool:
    """
    Exporta un diccionario de DataFrames a un solo archivo Excel en un directorio específico
    y aplica autoajuste de columnas.
    """
    if not isinstance(dataframes_dict, dict) or not dataframes_dict:
        print("Error: No se proporcionaron datos válidos para exportar.")
        return False
    
    # Validamos que el directorio de salida exista
    full_output_dir = os.path.join(os.getcwd(), output_dir)
    if not os.path.exists(full_output_dir):
        os.makedirs(full_output_dir)
        print(f"Carpeta creada: {full_output_dir}")

    # Generamos el nombre de archivo con fecha
    timestamp = datetime.now().strftime("%d-%m-%Y %H-%M-%S")
    base_name, ext = os.path.splitext(filename)
    if ext.lower() != '.xlsx':
        ext = '.xlsx'

    outputFileName = f"{base_name}_{timestamp}{ext}"
    outputPath = os.path.join(full_output_dir, outputFileName)

    print(f"\n Iniciando exportación a: {outputPath}...")

    # Crear el archivo Excel
    try:
        with pd.ExcelWriter(outputPath, engine='openpyxl') as writer:
            for sheet_name, df in dataframes_dict.items():
                if isinstance(df, pd.DataFrame):
                    
                    # 1. Escribir el DataFrame en la hoja
                    df.to_excel(writer, sheet_name=sheet_name, index=False)
                    print(f"-> Hoja '{sheet_name}' agregada al archivo.")

                    # 2. Acceder al objeto de la hoja y aplicar el formato
                    worksheet = writer.sheets[sheet_name]
                    auto_adjust_column_width(worksheet, df) # <--- Función de Autoajuste!
                    
                else:
                    print(f"Advertencia: El elemento '{sheet_name}' no es un DataFrame válido y fue omitido.")
        
        print(f"\n El informe consolidado se exportó satisfactoriamente en: {outputPath}")
        return True

    except Exception as e:
        print(f"Error al exportar el excel: {e}")
        return False