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

def ingresar_entero(mensaje:str, mensaje_error:str="Error, Debe ingresar un numero entero") -> int:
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

def ingresar_cadena(mensaje:str, mensaje_error:str="Debe Ingresar un Dato valido.") -> str:
    
    cadena = input(mensaje)
    while len(cadena) == 0:
        print(mensaje_error)
        cadena = input(mensaje)
    return cadena