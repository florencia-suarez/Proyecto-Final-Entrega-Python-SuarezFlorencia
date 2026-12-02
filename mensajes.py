import os
from datetime import datetime
from colorama import Fore, Style, init
from pathlib import Path

init(autoreset=True)


# CONFIGURACION
BASE_DIR = Path(__file__).resolve().parent
RUTA_DB = BASE_DIR / "inventario.db"
CARPETA_LOGS = BASE_DIR / "logs"
RUTA_LOG = f"{CARPETA_LOGS}/inventario.log"

os.makedirs(CARPETA_LOGS, exist_ok=True)


# LIMPIAR PANTALLA
def limpiar_pantalla():
    os.system("cls" if os.name == "nt" else "clear")


# REGISTRO DE LOGS
def registrar_log(nivel, mensaje):
    """ agregar una linea al archivo .log """
    fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    linea = f"{fecha_hora} | {nivel} | {mensaje}\n"
    with open(RUTA_LOG,"a",encoding="utf-8") as archivo:
        archivo.write(linea)


# MENSAJES CON COLORAMA
def mostrar_titulo(texto):
    print()
    print(Fore.YELLOW + f"═════════════ {texto} ═════════════\n")

def mostrar_exito(texto):
    print(Fore.GREEN + f"\n✔ {texto}")

def mostrar_error(texto):
    print(Fore.RED + f"\n✘ {texto}")

def mostrar_aviso(texto):
    print(Fore.YELLOW + f"\n! {texto}")


# VOLVER AL MENU PRINCIPAL
def volver_menu():
    print()
    print(Fore.YELLOW + "═════════════════════════════════════════════════")
    print(Fore.YELLOW + "    Presiona ENTER para volver al menú..." )
    print(Fore.YELLOW + "═════════════════════════════════════════════════")
    input()