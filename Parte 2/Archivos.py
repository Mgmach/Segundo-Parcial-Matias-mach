import json
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

def guardar_json(ruta_archivo:str, objeto_guadar:any) -> bool:
    """Guarda un objeto Python en un archivo JSON, sobreescribiendo el contenido anterior.
    Args:
        ruta_archivo (str): ruta del archivo JSON donde se guardarán los datos.
        objeto_guadar (any): objeto Python a serializar y guardar (lista de diccionarios).
    Returns:
        bool: True si se guardó correctamente, False si la ruta no es un string válido.
    """
    if type(ruta_archivo) == str:
        retorno = True
        with open(ruta_archivo, "w", encoding="utf-8") as archivo:
            json.dump(objeto_guadar, archivo, indent=4)
        del archivo
    else:
        retorno = False

    return retorno

def leer_json(nombre_archivo:str) -> list | None:
    """Lee un archivo JSON y devuelve su contenido como lista de diccionarios.
    Args:
        nombre_archivo (str): nombre o ruta del archivo JSON a leer.
    Returns:
        list | None: lista de diccionarios con los datos del archivo,
                     o None si el archivo no existe o la ruta no es válida.
    """
    if type(nombre_archivo) == str and os.path.exists(nombre_archivo):
        with open(nombre_archivo, "r") as archivo:
            alumnos = json.load(archivo)
    else:
        alumnos = None

    return alumnos