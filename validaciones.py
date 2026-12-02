from colorama import Fore
from mensajes import mostrar_error


# VALIDACIONES DE LOS DATOS
def pedir_texto(mensaje, obligatorio=True, actual=None):
    while True:
        if actual is not None:
            texto = input(f"{Fore.BLUE}{mensaje} [{actual}]: {Fore.RESET}").strip()
            if texto == "":
                return actual
        else:
            texto = input(f"{mensaje}: {Fore.RESET}").strip()
        if texto == "" and obligatorio:
            mostrar_error("Este campo no puede estar vacío.")
            continue
        return texto


def pedir_entero(mensaje, actual=None):
    while True:
        if actual is not None:
            texto = input(f"{Fore.BLUE}{mensaje} [{actual}]: {Fore.RESET}").strip()
            if texto == "":
                return actual
        else:
            texto = input(f"{mensaje}: {Fore.RESET}").strip()
        try:
            numero = int(texto)
            if numero < 0:
                mostrar_error("El número no puede ser negativo.")
                continue
            return numero
        except ValueError:
            mostrar_error("Ingresá un número entero válido (ej: 10).")


def pedir_decimal(mensaje, actual=None):
    while True: 
        if actual is not None: 
            texto = input(f"{Fore.BLUE}{mensaje} [{actual}]: {Fore.RESET}").strip()
            if texto == "":
                return actual
        else:
            texto = input(f"{mensaje}: {Fore.RESET}").strip()
        try:
            numero = float(texto.replace(",", "."))
            if numero < 0:
                mostrar_error("El número no puede ser negativo.")
                continue
            return numero
        except ValueError:
            mostrar_error("Ingresá un número válido (ej: 1999.99).")


def confirmar(mensaje:str) -> bool:
    respuesta = input(f"{mensaje} (s/n): ").strip().lower()
    return respuesta == "s"