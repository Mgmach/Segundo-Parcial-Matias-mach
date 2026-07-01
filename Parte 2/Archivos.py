import json
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

def guardar_json(ruta_archivo:str, objeto_guadar:any) -> bool:
    if type(ruta_archivo) == str:
        retorno = True
        with open(ruta_archivo,"w", encoding="utf-8") as archivo:
            json.dump(objeto_guadar, archivo, indent=4)
        del archivo
    else:
        retorno = False

    return retorno

def leer_json(nombre_archivo:str) -> dict | None:
    if type(nombre_archivo) == str and os.path.exists(nombre_archivo):
        with open(nombre_archivo,"r") as archivo:
            alumnos = json.load(archivo)
    else:
        alumnos = None

    return alumnos
