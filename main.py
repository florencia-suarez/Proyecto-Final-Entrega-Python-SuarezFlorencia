# IMPORTACION
from colorama import Fore, Style, init
from basededatos import crear_tabla
from funcionalidades import registrar_producto, actualizar_producto, eliminar_producto, ver_productos, buscar_productos, reporte_stock_bajo
from mensajes import limpiar_pantalla, registrar_log, mostrar_error

init(autoreset=True)


# MENU PRINCIPAL
def mostrar_menu():
        
        print(Fore.BLUE + Style.BRIGHT + "╔══════════════════════════════════════════╗" + Style.RESET_ALL)
        print(Fore.BLUE + Style.BRIGHT + "║" + Fore.YELLOW + Style.BRIGHT + "          SISTEMA DE INVENTARIO           " + Fore.BLUE + "║" + Style.RESET_ALL)
        print(Fore.BLUE + Style.BRIGHT + "╠══════════════════════════════════════════╣" + Style.RESET_ALL)
        print(Fore.BLUE + Style.BRIGHT + "║" + Fore.CYAN + "  1. Registrar producto                   " + Fore.BLUE + Style.BRIGHT + "║" + Style.RESET_ALL)
        print(Fore.BLUE + Style.BRIGHT + "║" + Fore.CYAN + "  2. Ver productos                        " + Fore.BLUE + Style.BRIGHT + "║" + Style.RESET_ALL)
        print(Fore.BLUE + Style.BRIGHT + "║" + Fore.CYAN + "  3. Actualizar productos                 " + Fore.BLUE + Style.BRIGHT + "║" + Style.RESET_ALL)
        print(Fore.BLUE + Style.BRIGHT + "║" + Fore.CYAN + "  4. Eliminar productos                   " + Fore.BLUE + Style.BRIGHT + "║" + Style.RESET_ALL)
        print(Fore.BLUE + Style.BRIGHT + "║" + Fore.CYAN + "  5. Buscar productos                     " + Fore.BLUE + Style.BRIGHT + "║" + Style.RESET_ALL)
        print(Fore.BLUE + Style.BRIGHT + "║" + Fore.CYAN + "  6. Reporte de stock bajo                " + Fore.BLUE + Style.BRIGHT + "║" + Style.RESET_ALL)
        print(Fore.BLUE + Style.BRIGHT + "║" + Fore.CYAN + "  7. Salir                                " + Fore.BLUE + Style.BRIGHT + "║" + Style.RESET_ALL)
        print(Fore.BLUE + Style.BRIGHT + "╚══════════════════════════════════════════╝" + Style.RESET_ALL)


# FUNCIÓN PRINCIPAL
def main():
    crear_tabla()
    acciones = {
        "1": registrar_producto,
        "2": ver_productos,
        "3": actualizar_producto,
        "4": eliminar_producto,
        "5": buscar_productos,
        "6": reporte_stock_bajo
    }

    while True:
        limpiar_pantalla()
        mostrar_menu()

        opcion = input(Fore.GREEN + Style.BRIGHT + "  Elegir una opción (1-7): " + Style.RESET_ALL).strip()

        if opcion == "7":
            registrar_log("INFO", "Programa finalizado.")
            limpiar_pantalla()

            print(Fore.YELLOW + "══════════════════════════════════════════════" + Style.RESET_ALL)
            print(Fore.YELLOW + "\n\n ¡Muchas gracias por usar nuestro sistema!" + Style.RESET_ALL)
            print(Fore.YELLOW + "                    😊                   \n\n")
            print(Fore.YELLOW + "══════════════════════════════════════════════" + Style.RESET_ALL)
            input()
            break

        elif opcion in acciones:
            limpiar_pantalla() # LIMPIA EL MENU ANTES DE MOSTRAR LA OPCION ELEGIDA
            acciones[opcion]() # EJECUTA LA FUNCION SELECCIONADA
        else:
           mostrar_error("Opción inválida. Intenta nuevamente.")
           input(Fore.YELLOW + "\nPresione ENTER para continuar...")


# EJECUTA EL PROGRAMA
if __name__ == "__main__":
   main()