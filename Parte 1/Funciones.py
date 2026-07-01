from Input import *
import os
from datetime import date

os.chdir(os.path.dirname(os.path.abspath(__file__)))

def agregar_elemento(lista:list, elemento:any) -> list: #append
    lista[len(lista):] = [elemento]
    return lista

def separar_cadena(cadena:str, separador:str) -> list:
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

def crear_fila_alumno(lista:list) -> list:
    fila = []
    if type(lista) == list and len(lista) > 0:
        for i in range(0, len(lista)):  
            agregar_elemento(fila, int(lista[i]))
    return fila

def leer_csv_notas(nombre_archivo:str) -> list:
    matriz = []

    if os.path.exists(nombre_archivo):
        with open(nombre_archivo, 'r', encoding="utf-8") as archivo:
            archivo.readline()
            for linea in archivo:
                linea = reemplazar_caracteres(linea, "\n", "")
                if len(linea) > 0:
                    lista = separar_cadena(linea, ",")
                    fila = crear_fila_alumno(lista)
                    agregar_elemento(matriz, fila)

    return matriz

def reemplazar_caracteres(cadena_original:str, caracter_viejo:str, caracter_nuevo:str) -> str:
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

def cargar_notas_manual() -> list:
    matriz = []
    for i in range(7):
        fila = []
        print(f"\n--- Alumno {i + 1} ---")
        for j in range(3):
            nota = ingresar_entero_rango(
                f"  Trimestre {j + 1}: ",
                "  Error: la nota debe estar entre 1 y 10.",
                1,
                10
            )
            agregar_elemento(fila, nota)
        agregar_elemento(matriz, fila)
    return matriz

def cargar_datos_csv(nombre_archivo:str) -> list:
    matriz = []

    if os.path.exists(nombre_archivo):
        with open(nombre_archivo, 'r', encoding="utf-8") as archivo:
            archivo.readline()
            for linea in archivo:
                linea = reemplazar_caracteres(linea, "\n", "")
                if len(linea) > 0:
                    lista = separar_cadena(linea, ",")
                    fila = []
                    for i in range(len(lista)):  # desde 0, no desde 1
                        agregar_elemento(fila, int(lista[i]))
                    agregar_elemento(matriz, fila)

    return matriz

def elejir_carga() -> tuple:
    notas = []
    es_manual = False
    eleccion = ingresar_entero_rango("Desea: 1.Cargar Notas de forma Manual. o 2.Cargar desde el archivo csv: ", "Elija una de las opciones.", 1, 2)
    if eleccion == 1:
        notas = cargar_notas_manual()
        es_manual = True
    if eleccion == 2:
        notas = cargar_datos_csv("notas.csv")
        
    return notas, es_manual

def buscar_por_nota_menor(lista_alumnos:list, minimo_nota:int) -> None:
    lista_desaprobados = []
    for i in range(len(lista_alumnos)):
        for j in range(len(lista_alumnos[i])):
            if lista_alumnos[i][j] < minimo_nota:
                agregar_elemento(lista_desaprobados, lista_alumnos[i])
                break
    print(f"Alumnos: {lista_desaprobados}")
    return lista_desaprobados

def calcular_promedio_columna(lista_alumnos: list, columna: int) -> float:
    total = 0
    for i in range(len(lista_alumnos)):
        total += lista_alumnos[i][columna]
    return total / len(lista_alumnos)

def guardar_csv(lista_alumnos: list) -> None:
    fecha = date.today()
    nombre_archivo = str(fecha.day) + "-" + str(fecha.month) + "-" + str(fecha.year) + ".csv"
    
    with open(nombre_archivo, 'w', encoding="utf-8") as archivo:
        archivo.write("trimestre1,trimestre2,trimestre3\n")
        for i in range(len(lista_alumnos)):
            linea = ""
            for j in range(len(lista_alumnos[i])):
                linea += str(lista_alumnos[i][j])
                if j < len(lista_alumnos[i]) - 1:
                    linea += ","
            archivo.write(linea + "\n")

def mostrar_porcentaje(lista_alumnos: list) -> None:
    total = len(lista_alumnos)
    desaprobados = buscar_por_nota_menor(lista_alumnos, 7)
    cantidad_desaprobados = len(desaprobados)
    cantidad_aprobados = total - cantidad_desaprobados

    porcentaje_aprobados = (cantidad_aprobados * 100) / total
    porcentaje_desaprobados = (cantidad_desaprobados * 100) / total

    print(f"Aprobados: {porcentaje_aprobados}%")
    print(f"Desaprobados: {porcentaje_desaprobados}%")

def mostrar_mejor_trimestre(lista_alumnos:list) -> None:
    promedio_1 = calcular_promedio_columna(lista_alumnos, 0)
    promedio_2 = calcular_promedio_columna(lista_alumnos, 1)
    promedio_3 = calcular_promedio_columna(lista_alumnos, 2)

    promedios = [promedio_1, promedio_2, promedio_3]

    maximo = promedios[0]
    for i in range(len(promedios)):
        if promedios[i] > maximo:
            maximo = promedios[i]

    for i in range(len(promedios)):
        if promedios[i] == maximo:
            print(f"Trimestre {i + 1} con promedio de: {promedios[i]}")