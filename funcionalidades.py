from colorama import Fore, Style
from basededatos import ejecutar_consulta
from validaciones import pedir_texto, pedir_entero, pedir_decimal, confirmar
from mensajes import mostrar_titulo, mostrar_exito, mostrar_error, mostrar_aviso,registrar_log, volver_menu, limpiar_pantalla


# LOGICA DE CRUD
# MOSTRAR PRODUCTOS ( READ )
def mostrar_tabla(productos, id_resaltado=None):
    if not productos:
        mostrar_aviso("No hay productos para mostrar.")
        return
    
    print(Fore.MAGENTA + "=" * 100 + Style.RESET_ALL)
    print(Fore.BLUE +
        f"{'ID':<5}"
        f"{'NOMBRE':<20}"
        f"{'DESCRIPCIÓN':<25}"
        f"{'CANTIDAD':<12}"
        f"{'CATEGORÍA':<20}"
        f"{'PRECIO':<12}"
        + Style.RESET_ALL
    )
    print(Fore.MAGENTA + "-" * 100)

    for producto in productos:
        id_producto, nombre, descripcion, cantidad, precio, categoria = producto
        
        if id_producto == id_resaltado:
            color = Fore.RED + Style.BRIGHT
            color_precio = Fore.RED + Style.BRIGHT
        else:
            color = ""
            color_precio = Fore.GREEN
        print(color +
            f"{id_producto:<5}"
            f"{nombre[:19]:<20}"
            f"{(descripcion or '')[:24]:<25}"
            f"{cantidad:<12}"
            f"{(categoria or '')[:19]:<20}"
            f"{color_precio}${precio:<11.2f}{Style.RESET_ALL}"
        )
    print(Fore.MAGENTA + "=" * 100)


# OBTENER PRODUCTO POR ID
def obtener_producto_por_id(id_producto):
    sql = "SELECT * FROM productos WHERE id = ?"
    productos = ejecutar_consulta(
        sql,
        (id_producto,),
        traer_datos=True
    )
    return productos[0] if productos else None


# FUNCIONALIDADES
# 1.REGISTRAR PRODUCTO
def registrar_producto():
    mostrar_titulo("REGISTRAR PRODUCTO")

    nombre = pedir_texto(Fore.CYAN + "Nombre")
    descripcion = pedir_texto(Fore.CYAN + "Descripción (opcional)", obligatorio=False)
    cantidad = pedir_entero(Fore.CYAN + "Cantidad")
    precio = pedir_decimal(Fore.CYAN + "Precio")
    categoria = pedir_texto(Fore.CYAN +"Categoría (opcional)", obligatorio=False)

    sql = """
        INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria)
        VALUES (?, ?, ?, ?, ?)
        """

    filas = ejecutar_consulta(sql, (nombre, descripcion, cantidad, precio, categoria))
    if filas > 0:
        mostrar_exito(f"Producto '{nombre}' registrado correctamente.")
        registrar_log("INFO", f"Producto registrado: {nombre} (cant: {cantidad}, precio: {precio})")
    
    volver_menu()


# 2.VER TODOS LOS PRODUCTOS
def ver_productos():
    mostrar_titulo("LISTADO DE PRODUCTOS")
    productos = ejecutar_consulta("SELECT * FROM productos ORDER BY id", traer_datos=True)
    mostrar_tabla(productos)
    registrar_log("INFO", "Se consultó el listado de productos.")

    volver_menu()


# 3.ACTUALIZAR PRODUCTO
def actualizar_producto():
    mostrar_titulo("ACTUALIZAR PRODUCTO")
    id_producto = pedir_entero(Fore.MAGENTA + "ID del producto a actualizar")
    producto = obtener_producto_por_id(id_producto)

    if producto is None:
        mostrar_error(f"No existe un producto con ID {id_producto}.")
        volver_menu()
        return

    _, nombre, descripcion, cantidad, precio, categoria = producto

    mostrar_aviso("Presioná Enter para mantener el valor actual.\n")

    nuevo_nombre = pedir_texto(Fore.BLUE + "Nombre", actual=nombre)
    nueva_descripcion = pedir_texto(Fore.BLUE + "Descripción", actual=descripcion or "")
    nueva_cantidad = pedir_entero(Fore.BLUE + "Cantidad", actual=cantidad)
    nuevo_precio = pedir_decimal(Fore.BLUE + "Precio", actual=precio)
    nueva_categoria = pedir_texto(Fore.BLUE + "Categoría", actual=categoria or "")

    sql = """
        UPDATE productos
        SET nombre = ?, descripcion = ?, cantidad = ?, precio = ?, categoria = ?
        WHERE id = ?
    """

    filas = ejecutar_consulta(sql, (nuevo_nombre, nueva_descripcion, nueva_cantidad, nuevo_precio, nueva_categoria, id_producto))

    if filas > 0:
        mostrar_exito("Producto actualizado correctamente.")
        registrar_log("INFO", f"Producto actualizado: ID {id_producto} ({nuevo_nombre})")
    
    volver_menu()


# 4. ELIMINAR PRODUCTO
def eliminar_producto():
    mostrar_titulo("ELIMINAR PRODUCTO")

    # MOSTRAR LA TABLA CON TODOS LOS PRODUCTOS
    productos = ejecutar_consulta(
        "SELECT * FROM productos ORDER BY id",
        traer_datos=True
    )
    if not productos:
        mostrar_aviso("No hay productos registrados para eliminar.")
        volver_menu()
        return   
    mostrar_tabla(productos)

    # SELECCIONAR EL ID DEL PRODUCTO
    id_producto = pedir_entero(Fore.RED + "\nID del producto a eliminar" )
    producto = obtener_producto_por_id(id_producto)

    if producto is None:
        mostrar_error(f"No existe un producto con ID {id_producto}.")
        volver_menu()
        return

    # LIMPIAR PANTALLA Y VOLVER A MOSTRAR LA TABLA
    limpiar_pantalla()
    mostrar_titulo("ELIMINAR PRODUCTO")

    # MOSTRAR EL PRODUCTO SELECCIONADO CON COLOR
    mostrar_tabla(productos, id_resaltado=id_producto)

    # CONFIRMAR ELIMINACION
    if not confirmar(Fore.GREEN + "\n¿Seguro que querés eliminarlo?"):
        mostrar_aviso("Eliminación cancelada.")
        volver_menu()
        return
    
    # ELIMINAR DE LA BASE DE DATOS
    filas = ejecutar_consulta("DELETE FROM productos WHERE id = ?", (id_producto,))
    if filas > 0:
        mostrar_exito("Producto eliminado correctamente.")
        registrar_log("WARNING", f"Producto eliminado: ID {id_producto} ({producto[1]})")
    volver_menu()


# 5.BUSCAR PRODUCTOS
def buscar_productos():
    mostrar_titulo ("BUSCAR PRODUCTOS")

    print(Fore.CYAN + "1. Buscar por ID")
    print(Fore.CYAN + "2. Buscar por nombre")
    print(Fore.CYAN + "3. Buscar por categoría")
    print(Fore.YELLOW + "\n═════════════════════════════════════════════")

    opcion = input(Fore.GREEN + "\nElegí una opción: " + Style.RESET_ALL).strip()

    if opcion == "1":
        id_producto = pedir_entero(Fore.BLUE + "\nIngresá el ID")
        sql = "SELECT * FROM productos WHERE id = ?"

        productos = ejecutar_consulta(
            sql,
            (id_producto,),
            traer_datos=True
        )

    elif opcion == "2":
        nombre = pedir_texto(Fore.BLUE + "\nIngresá el nombre")
        sql = "SELECT * FROM productos WHERE nombre LIKE ?"

        productos = ejecutar_consulta(
            sql,
            (f"%{nombre}%",),
            traer_datos=True
        )

    elif opcion == "3":
        categoria = pedir_texto(Fore.BLUE + "\nIngresá la categoría")

        sql = "SELECT * FROM productos WHERE categoria LIKE ?"

        productos = ejecutar_consulta(
            sql,
            (f"%{categoria}%",),
            traer_datos=True
        )

    else:
        mostrar_error("Opción inválida.")
        volver_menu()
        return

    if productos:
        mostrar_tabla(productos)
    else:
        mostrar_aviso("No se encontraron productos.")
    registrar_log("INFO", f"Búsqueda de productos realizada. Opción: {opcion}")
    volver_menu()


# 6.REPORTE DE STOCK BAJO
def reporte_stock_bajo():
    mostrar_titulo("REPORTE DE STOCK BAJO")

    limite = pedir_entero(Fore.MAGENTA + "\nIngresá el límite de cantidad")

    sql = """
        SELECT * FROM productos
        WHERE cantidad <= ?
        ORDER BY cantidad ASC
    """

    productos = ejecutar_consulta(
        sql,
        (limite,),
        traer_datos=True
    )

    if productos:
        print(Fore.YELLOW + f"\nProductos con stock menor o igual a {limite}: ")
        mostrar_tabla(productos)

        registrar_log(
            "INFO",
            f"Reporte de stock bajo generado. Límite: {limite}"
        )
    else:
        mostrar_exito("No hay productos con stock bajo.")
    volver_menu()