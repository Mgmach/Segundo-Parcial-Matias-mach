def verificar_cadena_entera(cadena:str) -> bool:
    if len(cadena) > 0 and cadena != "-":
        bandera_entero = True
        for i in range(len(cadena)):
            caracter = cadena[i]
            ascii_caracter = ord(caracter)
            if ascii_caracter > 57 or ascii_caracter < 48 and (i != 0 or caracter != "-"):
                bandera_entero = False
                break
    else:
        bandera_entero = False
    
    return bandera_entero

def ingresar_entero(mensaje:str, mensaje_error:str="Error, Debe ingresar usn numero entero") -> int:
    numero_entero = input(mensaje)
    while not verificar_cadena_entera(numero_entero):
        print(mensaje_error)
        numero_entero = input(mensaje)
    
    numero_entero = int(numero_entero)

    return numero_entero

def ingresar_entero_rango(mensaje:str, mensaje_error:str, minimo:int = 0, maximo = 10000) -> int:
    numero_entero = ingresar_entero(mensaje)
    while numero_entero < minimo or numero_entero > maximo:
        print(mensaje_error)
        numero_entero = ingresar_entero(mensaje)

    return numero_entero

def es_flotante(cadena:any) -> bool:
    """
    Devuelve True si la cadena representa un número flotante válido
    (un único punto decimal, dígitos antes y después).
    """
    if len(cadena) == 0:
        return False

    punto_encontrado = False
    inicio = 0

    if cadena[0] == "-":
        inicio = 1

    if inicio == len(cadena):
        return False

    for i in range(inicio, len(cadena)):
        caracter = cadena[i]
        if caracter == ".":
            if punto_encontrado:
                return False  
            punto_encontrado = True
        else:
            codigo = ord(caracter)
            if codigo < 48 or codigo > 57:
                return False 

    return True

def ingresar_flotante(mensaje:str, mensaje_error="Error, debe ingresar un número decimal") -> float:
    numero = input(mensaje)
    while not es_flotante(numero):
        print(mensaje_error)
        numero = input(mensaje)
    return float(numero)

def ingresar_flotante_rango(mensaje:str, mensaje_error:str, minimo:int, maximo:int) -> float:
    numero = ingresar_flotante(mensaje)
    while numero < minimo or numero > maximo:
        print(mensaje_error)
        numero = ingresar_flotante(mensaje)
    return numero

def ingresar_cadena(mensaje:str, mensaje_error:str="Debe Ingresar un Dato valido.") -> str:
    
    cadena = input(mensaje)
    while len(cadena) == 0:
        print(mensaje_error)
        cadena = input(mensaje)
    return cadena

def es_letra(caracter:any) -> any:
    """Devuelve True si el caracter es una letra o un espacio."""
    codigo = ord(caracter)
    return (65 <= codigo <= 90) or (97 <= codigo <= 122) or codigo == 32

def es_nombre_valido(cadena:any) -> bool:
    """Valida que la cadena tenga al menos 3 caracteres y sean solo letras/espacios."""
    valido = len(cadena) >= 3
    if valido:
        for i in range(len(cadena)):
            if not es_letra(cadena[i]):
                valido = False
                break
    return valido

def pedir_nombre_apellido(mensaje:str) -> str:
    dato = ingresar_cadena(mensaje)
    while not es_nombre_valido(dato):
        print("  Error: debe ingresar al menos 3 letras, sin números ni símbolos.")
        dato = ingresar_cadena(mensaje)
    return dato

def pedir_año_egreso() -> int:
    return ingresar_entero_rango(
        "Ingrese año de egreso (1991-2026): ",
        "  Error: el año debe estar entre 1991 y 2026.",
        1991, 2026
    )

def pedir_plan() -> int:
    planes_validos = [1991, 2003, 2024]
    plan = ingresar_entero_rango(
        "Ingrese plan (1991/2003/2024): ",
        "  Error: el plan debe ser 1991, 2003 o 2024.",
        1991, 2024
    )
    while plan not in planes_validos:
        print("  Error: el plan debe ser 1991, 2003 o 2024.")
        plan = ingresar_entero_rango(
            "Ingrese plan (1991/2003/2024): ",
            "  Error: el plan debe ser 1991, 2003 o 2024.",
            1991, 2024
        )
    return plan

def a_minuscula(caracter):
    codigo = ord(caracter)
    if 65 <= codigo <= 90:  # A-Z
        return chr(codigo + 32)
    return caracter

def cadena_a_minuscula(cadena):
    resultado = ""
    for i in range(len(cadena)):
        resultado = resultado + a_minuscula(cadena[i])
    return resultado
