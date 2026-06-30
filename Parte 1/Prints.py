from Input import *
from Funciones import *

def mostrar_menu_inicio() -> None:
    """Muestra el menu principal con todas las opciones disponibles.
    """
    print("=" * 60)
    print(" " * 15 + "Seleccione una opcion:")
    print("=" * 60)
    print(" 1) Cargar Notas")
    print(" 2) Mostrar alumnos desaprobados")
    print(" 3) Mostrar alumnos aplazados")
    print(" 4) Mostrar porcentaje de aprobados y desaprobados")
    print(" 5) Mostrar cuál fue el trimestre con mejor promedio")
    print(" 6) Salir del sistema.")
    print("=" * 60)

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

    