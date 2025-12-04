import json

def cargar_faq(ruta):
    """Carga las preguntas y respuestas desde un archivo JSON."""
    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            data = json.load(archivo)
        return data
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo {ruta}")
        return []
    except json.JSONDecodeError:
        print(f"Error: El archivo {ruta} no tiene formato JSON válido")
        return []
