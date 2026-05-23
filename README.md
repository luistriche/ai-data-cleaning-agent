# AI Data Cleaning Agent

Agente automatico de limpieza de datos impulsado por **Google Gemini AI**.

## Funcionalidad

Lee archivos CSV desde la carpeta `sucursales/`, utiliza inteligencia artificial para:
1. Corregir valoraciones (ratings > 5 se ajustan a 5)
2. Separar columna `lat-long` en `lat` y `long`
3. Asegurar que longitudes sean negativas (formato correcto)
4. Eliminar filas duplicadas

Los archivos limpios se guardan en `sucursales_limpias/`.

## Requisitos

- Python 3.9+
- Google Gemini API key

## Instalacion

```bash
pip install -r requirements.txt
cp .env.example .env
# Edita .env con tu API key de Google Gemini
```

## Uso

```bash
python mi_analista.py
```

## Proyecto

Creado por Luis Triche como parte de su portafolio de Ciencia de Datos.
