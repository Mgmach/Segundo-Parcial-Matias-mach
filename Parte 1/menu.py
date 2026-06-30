from Input import *
from Funciones import *
from Prints import *

def elegir_menu() -> int:
    """Solicita al usuario que elija una opcion del menu y la valida.
    """
    num = ingresar_entero_rango(
        "Elija una opcion: ",
        "Error, debe elegir una opcion valida",
        maximo=6
    )
    return num

def iniciar_menu() -> None:
    """Inicia el loop principal del menu, controla el flujo del programa
    y llama a las funciones correspondientes segun la opcion elegida.
    Impide el acceso a opciones que requieren datos cargados previamente.
    """    
    lista_alumnos = []
    datos_cargados = False
    carga_manual = False

    while True:
        mostrar_menu_inicio()
        eleccion = elegir_menu()

        if eleccion == 13:
            print("Saliendo del sistema...")
            break

        if eleccion != 1 and not datos_cargados and not (eleccion == 11 or eleccion == 12):
            print("Primero debe cargar los datos de los votos.")
        else:
            match eleccion:
                case 1:
                    lista_alumnos, carga_manual = elejir_carga()
                    datos_cargados = True
                case 2:
                    buscar_por_nota_menor(lista_alumnos, 7)
                case 3:
                    buscar_por_nota_menor(lista_alumnos, 4)
                case 4:
                    mostrar_porcentaje(lista_alumnos)
                case 5:
                    mostrar_mejor_trimestre(lista_alumnos)
                case 6:
                    if carga_manual:
                            guardar_csv(lista_alumnos)
                    print("Saliendo del sistema...")
                    break
                    
        input("\nPresione Enter para continuar...")
