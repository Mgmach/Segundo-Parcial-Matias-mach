from Input import *
from Archivos import *
from Prints import *
import os
import random

def agregar_elemento(lista:list, elemento:any) -> list:
    """Agrega un elemento al final de una lista (equivalente a append,
    implementado sin usar métodos de lista no vistos en clase).
    Args:
        lista (list): lista a la que se agregará el elemento.
        elemento (any): elemento a agregar.
    Returns:
        list: lista con el elemento agregado.
    """
    lista[len(lista):] = [elemento]
    return lista

def separar_cadena(cadena:str, separador:str) -> list:
    """Separa una cadena en una lista de subcadenas usando un separador,
    sin usar métodos de la clase str.
    Args:
        cadena (str): cadena a separar.
        separador (str): carácter separador.
    Returns:
        list: lista de subcadenas resultantes.
    """
    lista_separada = []
    if type(cadena) == str and type(separador) == str:
        palabra_actual = ""

        for i in range(len(cadena)):
            if cadena[i] == separador:
                lista_separada.append(palabra_actual)
                palabra_actual = ""
            else:
                palabra_actual += cadena[i]

    lista_separada.append(palabra_actual)        

    return lista_separada

def reemplazar_caracteres(cadena_original:str, caracter_viejo:str, caracter_nuevo:str) -> str:
    """Reemplaza todas las ocurrencias de un carácter en una cadena por otro,
    sin usar métodos de la clase str.
    Args:
        cadena_original (str): cadena sobre la que se realizará el reemplazo.
        caracter_viejo (str): carácter a reemplazar.
        caracter_nuevo (str): carácter de reemplazo.
    Returns:
        str: cadena con los caracteres reemplazados, o cadena vacía si los parámetros no son válidos.
    """
    if type(cadena_original) == str and type(caracter_viejo) == str and type(caracter_nuevo) == str:
        cadena_nueva = ""

        for i in range(len(cadena_original)):
            if cadena_original[i] == caracter_viejo:
                cadena_nueva += caracter_nuevo
            else:
                cadena_nueva += cadena_original[i]

        return cadena_nueva
    else:
        return "" 

def elejir_carga(lista_alumnos:list) -> tuple:
    """Permite al usuario elegir entre carga manual o carga desde archivo JSON.
    Args:
        lista_alumnos (list): lista de alumnos actual del sistema.
    Returns:
        tuple: (lista_alumnos actualizada, es_manual) donde es_manual indica
               si los datos fueron cargados manualmente.
    """
    notas = []
    es_manual = False
    eleccion = ingresar_entero_rango("Desea: 1.Cargar Notas de forma Manual. o 2.Cargar desde el archivo csv: ", "Elija una de las opciones.", 1, 2)
    if eleccion == 1:
        notas = cargar_manual(lista_alumnos)
        es_manual = True
    if eleccion == 2:
        notas = cargar_desde_archivo(lista_alumnos, "alumnos.json")
        
    return notas, es_manual

def cargar_desde_archivo(lista_alumnos:list, nombre_archivo:str) -> list:
    """Carga la lista de alumnos desde un archivo JSON.
    Si ya hay alumnos cargados, le pregunta al usuario si desea
    mantenerlos (agregando los del archivo) o sobreescribirlos.
    Args:
        lista_alumnos (list): lista de alumnos actual del sistema.
        nombre_archivo (str): nombre del archivo JSON a leer.
    Returns:
        list: lista de alumnos actualizada con los datos del archivo.
    """
    datos_archivo = leer_json(nombre_archivo)

    if datos_archivo is None or len(datos_archivo) == 0:
        print("  No se pudieron cargar datos desde el archivo.")
        return lista_alumnos

    if len(lista_alumnos) > 0:
        print("\n  Ya existen alumnos cargados en el sistema.")
        print("  1. Mantener los datos actuales y agregar los del archivo")
        print("  2. Sobreescribir con los datos del archivo")
        opcion = ingresar_entero_rango("", "Elija una de las opciones.", 1, 2)

        if opcion == 1:
            for i in range(len(datos_archivo)):
                lista_alumnos.append(datos_archivo[i])
        else:
            lista_alumnos = datos_archivo
    else:
        lista_alumnos = datos_archivo

    print(f"  Se cargaron {len(datos_archivo)} alumno(s) desde el archivo.")
    return lista_alumnos

def legajo_existe(legajo:int, lista_alumnos:list) -> bool:
    """Verifica si un legajo ya existe en la lista de alumnos.
    Args:
        legajo (int): legajo a verificar.
        lista_alumnos (list): lista de alumnos donde buscar.
    Returns:
        bool: True si el legajo ya existe, False en caso contrario.
    """
    existe = False
    for i in range(len(lista_alumnos)):
        if lista_alumnos[i]["legajo"] == legajo:
            existe = True
            break
    return existe

def generar_legajo(lista_alumnos:list) -> int:
    """Genera un legajo aleatorio de 6 cifras que no esté repetido en la lista.
    Args:
        lista_alumnos (list): lista de alumnos para verificar que el legajo no se repita.
    Returns:
        int: legajo único de 6 cifras.
    """
    legajo = random.randint(100000, 999999)
    while legajo_existe(legajo, lista_alumnos):
        legajo = random.randint(100000, 999999)
    return legajo

def cargar_manual(lista_alumnos:list) -> list:
    """Carga un alumno de forma manual pidiendo todos sus datos al usuario.
    Genera el legajo automáticamente y pide confirmación antes de agregar el alumno.
    Args:
        lista_alumnos (list): lista de alumnos actual del sistema.
    Returns:
        list: lista de alumnos actualizada con el nuevo alumno (si fue confirmado).
    """
    print("\n--- Carga manual de alumno ---")
    nombre = pedir_nombre_apellido("Ingrese nombre: ")
    apellido = pedir_nombre_apellido("Ingrese apellido: ")
    egreso = pedir_año_egreso()
    plan = pedir_plan()
    nota_promedio = ingresar_flotante_rango("Ingresar Nota Promedio:", "Error, nota debe ser entre 6 y 10", 6, 10)
    legajo = generar_legajo(lista_alumnos)

    alumno = {
        "legajo": legajo,
        "nombre": nombre,
        "apellido": apellido,
        "egreso": egreso,
        "plan": plan,
        "nota_promedio": nota_promedio
    }

    print("\n  --- Datos a agregar ---")
    imprimir_alumno(alumno)
    confirmacion = input("¿Confirma el alta del alumno? (s/n): ")
    while confirmacion != "s" and confirmacion != "n":
        confirmacion = input("Ingrese 's' o 'n': ")

    if confirmacion == "s":
        lista_alumnos.append(alumno)
        print("  Alumno agregado correctamente.")
    else:
        print("  Carga cancelada.")

    return lista_alumnos

def buscar_por_plan(lista_alumnos:list) -> list:
    """Filtra los alumnos que pertenecen a un plan específico elegido por el usuario.
    Args:
        lista_alumnos (list): lista de alumnos a filtrar.
    Returns:
        list: lista de alumnos que pertenecen al plan seleccionado.
    """
    alumnos_plan = []
    plan_buscado = pedir_plan()

    for alumno in lista_alumnos:
        if alumno["plan"] == plan_buscado:
            agregar_elemento(alumnos_plan, alumno)
    return alumnos_plan

def buscar_egresados_anteriores_a(lista_alumnos:list, maximo:int) -> list:
    """Filtra y muestra los alumnos egresados antes o en el año indicado,
    junto con el promedio general de sus notas.
    Args:
        lista_alumnos (list): lista de alumnos a filtrar.
        maximo (int): año máximo de egreso (inclusive).
    Returns:
        list: lista de alumnos egresados hasta el año indicado.
    """
    alumnos_encontrados = []
    total_promedio = 0
    for alumno in lista_alumnos:
        if alumno["egreso"] <= maximo:
            agregar_elemento(alumnos_encontrados, alumno)
            total_promedio += alumno["nota_promedio"]
    if len(alumnos_encontrados) > 0:
        promedio_general = total_promedio / len(alumnos_encontrados)
        imprimir_lista_alumnos(alumnos_encontrados)
        print(f"Promedio General de busqueda: {promedio_general}")
    else:
        print("No se encontraron alumnos egresados en esa fecha.")
    return alumnos_encontrados

def contiene_subcadena(texto:str, subcadena:str) -> bool:
    """Verifica si una subcadena está contenida dentro de un texto,
    sin distinguir entre mayúsculas y minúsculas, sin usar métodos de la clase str.
    Args:
        texto (str): texto donde buscar.
        subcadena (str): subcadena a buscar dentro del texto.
    Returns:
        bool: True si la subcadena está contenida en el texto, False en caso contrario.
    """
    texto_min = cadena_a_minuscula(texto)
    sub_min = cadena_a_minuscula(subcadena)
    largo_texto = len(texto_min)
    largo_sub = len(sub_min)

    if largo_sub > largo_texto:
        return False

    for i in range(largo_texto - largo_sub + 1):
        encontrado = True
        for j in range(largo_sub):
            if texto_min[i + j] != sub_min[j]:
                encontrado = False
                break
        if encontrado:
            return True
    return False

def buscar_por_nombre_apellido(lista_alumnos:list) -> list:
    """Busca alumnos cuyo nombre o apellido contenga la cadena ingresada por el usuario.
    La búsqueda es parcial y no distingue entre mayúsculas y minúsculas.
    Args:
        lista_alumnos (list): lista de alumnos donde realizar la búsqueda.
    Returns:
        list: lista de alumnos que coinciden con la búsqueda.
    """
    busqueda = pedir_nombre_apellido("Ingresar nombre o apellido del alumno:")
    alumnos_encontrados = []

    for i in range(len(lista_alumnos)):
        nombre_coincide = contiene_subcadena(lista_alumnos[i]["nombre"], busqueda)
        apellido_coincide = contiene_subcadena(lista_alumnos[i]["apellido"], busqueda)

        if nombre_coincide or apellido_coincide:
            agregar_elemento(alumnos_encontrados, lista_alumnos[i])

    imprimir_lista_alumnos(alumnos_encontrados)
    print(f"  Se encontraron {len(alumnos_encontrados)} alumno(s).")

    return alumnos_encontrados

def buscar_mejores_promedios(lista_alumnos:list) -> list:
    """Filtra los alumnos con nota promedio mayor o igual a 9 (salón de la fama).
    Args:
        lista_alumnos (list): lista de alumnos a filtrar.
    Returns:
        list: lista de alumnos con promedio >= 9, ordenados de mayor a menor.
    """
    mejores_promedios = []

    for alumno in lista_alumnos:
        if alumno["nota_promedio"] >= 9:
            agregar_elemento(mejores_promedios, alumno)
    return mejores_promedios