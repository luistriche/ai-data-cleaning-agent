import os
import pandas as pd
from google import genai

client = genai.Client()

entrada = "sucursales"
salida = "sucursales_limpias"

if not os.path.exists(salida):
    os.makedirs(salida)

archivos_csv = [f for f in os.listdir(entrada) if f.endswith('.csv')]

print(f"Iniciando limpieza automatica de {len(archivos_csv)} archivos...\n")

for archivo in archivos_csv:
    ruta_in = os.path.join(entrada, archivo)
    ruta_out = os.path.join(salida, f"limpio_{archivo}")

    print(f"Procesando: {archivo}...")

    df = pd.read_csv(ruta_in)

    instruccion = f"""
Eres un experto en limpieza de datos (Data Cleaning). Revisa este dataset:
{df.to_markdown()}

Tareas:
1. Corrige las valoraciones (ratings) que sean mayores a 5 (ponles 5).
2. Separa la columna 'lat-long' en dos columnas nuevas: 'lat' y 'long'.
3. Asegúrate de que los valores de 'long' sean negativos.
4. Elimina filas duplicadas.

DEVUELVE UNICAMENTE los datos corregidos en formato CSV, sin explicaciones ni texto adicional.
"""

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=instruccion
        )

        with open(ruta_out, "w", encoding="utf-8") as f:
            f.write(response.text.strip().replace('```csv', '').replace('```', ''))

        print(f"Guardado en: {ruta_out}")

    except Exception as e:
        print(f"Error en {archivo}: {e}")

print(f"\nListo! Revisa la carpeta '{salida}' para tus datos impecables.")
