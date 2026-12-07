import random
import string

# =====================================================================
# GENERADOR DE CONTRASEÑAS SEGURAS - PASO 2 (VERSIÓN COMPLETA)
# =====================================================================

def solicitar_longitud():
    """
    Solicita la longitud deseada al usuario y valida que sea un número
    entero dentro de un rango seguro (mínimo 8, máximo 64 caracteres).
    """
    while True:
        entrada = input("Ingresa la longitud deseada de la contraseña (8 - 64): ")
        # Condicional para verificar que el texto ingresado sea numérico
        if entrada.isdigit():
            longitud = int(entrada)
            if 8 <= longitud <= 64:
                return longitud
            else:
                print(" Error: La longitud debe estar entre 8 y 64 caracteres.")
        else:
            print(" Error: Por favor, ingresa solo números enteros.")


def preparar_caracteres():
    """
    Permite al usuario elegir qué tipos de caracteres incluir mediante
    condicionales y valida que al menos una opción sea seleccionada.
    """
    while True:
        print("\n--- Configuración de Caracteres ---")
        incluir_mayus = input("¿Incluir letras MAYÚSCULAS? (s/n): ").strip().lower() == 's'
        incluir_num = input("¿Incluir NÚMEROS? (s/n): ").strip().lower() == 's'
        incluir_simb = input("¿Incluir SÍMBOLOS especiales? (s/n): ").strip().lower() == 's'

        # Las minúsculas se incluyen como base, más lo que elija el usuario
        pool = string.ascii_lowercase
        if incluir_mayus:
            pool += string.ascii_uppercase
        if incluir_num:
            pool += string.digits
        if incluir_simb:
            pool += string.punctuation

        # Validar que el conjunto de caracteres no esté vacío
        if len(pool) > 0:
            return pool
        else:
            print(" Debes seleccionar al menos un tipo de carácter.")


def generar_contrasena(longitud, caracteres):
    """
    Genera una contraseña aleatoria usando un bucle for según la longitud
    y el conjunto de caracteres seleccionado.
    """
    contrasena = ""
    for _ in range(longitud):
        contrasena += random.choice(caracteres)
    return contrasena


def evaluar_seguridad(contrasena):
    """
    Evalúa el nivel de seguridad de la contraseña generada analizando
    su longitud y la variedad de tipos de caracteres que contiene.
    """
    tiene_mayus = any(c.isupper() for c in contrasena)
    tiene_minus = any(c.islower() for c in contrasena)
    tiene_num = any(c.isdigit() for c in contrasena)
    tiene_simb = any(c in string.punctuation for c in contrasena)

    criterios_cumplidos = sum([tiene_mayus, tiene_minus, tiene_num, tiene_simb])

    if len(contrasena) >= 12 and criterios_cumplidos == 4:
        return "MUY ALTA "
    elif len(contrasena) >= 10 and criterios_cumplidos >= 3:
        return "ALTA "
    elif len(contrasena) >= 8 and criterios_cumplidos >= 2:
        return "MEDIA "
    else:
        return "BAJA "


def main():
    """
    Función principal que controla el flujo del programa y permite
    generar múltiples contraseñas mediante un ciclo while.
    """
    print("==============================================")
    print("   GENERADOR DE CONTRASEÑAS SEGURAS (v2.0)    ")
    print("==============================================")

    # Estructura repetitiva principal para que el usuario pueda repetir el proceso
    while True:
        longitud = solicitar_longitud()
        pool = preparar_caracteres()
        contrasena = generar_contrasena(longitud, pool)
        nivel_seguridad = evaluar_seguridad(contrasena)

        print("\n----------------------------------------------")
        print(f" Contraseña generada : {contrasena}")
        print(f" Nivel de seguridad  : {nivel_seguridad}")
        print("----------------------------------------------")

        # Preguntar al usuario si desea continuar o salir
        continuar = input("\n¿Deseas generar otra contraseña? (s/n): ").strip().lower()
        if continuar != 's':
            print("\n¡Gracias por usar el generador! Programa finalizado.")
            break


if __name__ == "__main__":
    main()