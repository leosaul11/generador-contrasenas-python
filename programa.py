import random
import string


def pedir_longitud():
    # Avance 1: lectura básica de la longitud deseada
    longitud = int(input("Ingresa la longitud de la contraseña: "))
    return longitud


def crear_contrasena(longitud):
    # Avance 1: conjunto base de letras y dígitos
    caracteres = string.ascii_letters + string.digits
    contrasena = ""

    for _ in range(longitud):
        contrasena += random.choice(caracteres)

    return contrasena


def main():
    print("=== Generador de Contraseñas (Avance 1) ===")
    longitud = pedir_longitud()
    resultado = crear_contrasena(longitud)
    print(f"Contraseña generada: {resultado}")


if __name__ == "__main__":
    main()