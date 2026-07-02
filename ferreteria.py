 # Importa la función obtener_conexion desde el archivo conexion.py
from conexion import obtener_conexion

import pyfiglet
from colorama import init, Fore, Back, Style

init()

# -------------------------------------------------------------------------------------------------

# Define una función para mostrar los productos registrados
def mostrar_productos():

    # Crea una conexión con la base de datos
    conexion = obtener_conexion()

    # Crea un cursor para ejecutar instrucciones SQL
    cursor = conexion.cursor()

    # Ejecuta una consulta SQL para obtener el id y nombre de todos los productos
    cursor.execute("SELECT id, nombre FROM productos")

    # Guarda todos los resultados de la consulta en la variable producto
    productos = cursor.fetchall()

    # Verifica si la lista de productos está vacía
    if len(productos) == 0:

        # Muestra mensaje si no hay productos registrados
        print("\n No hay productos registrados.\n")

    # Si sí hay productos registrados
    else:

        # Muestra el título del inventario
        print("\n===== INVENTARIO DE PRODUCTOS =====")

        # Recorre cada producto obtenido desde la base de datos
        for producto in productos:

            # Muestra el id y el nombre del producto
            print(f"{producto[0]}. {producto[1]}")

        # Imprime una línea en blanco
        print()

    # Cierra el cursor
    cursor.close()

    # Cierra la conexión con la base de datos
    conexion.close()


# Define una función para agregar productos
def agregar_producto():

    # Crea una conexión con la base de datos
    conexion = obtener_conexion()

    # Crea un cursor para ejecutar instrucciones SQL
    cursor = conexion.cursor()

    # Solicita al usuario el nombre del producto y elimina espacios innecesarios
    producto = input("Ingrese el nombre del producto: ").strip()

    # Verifica si el usuario escribió algo
    if producto:

        # Prepara la consulta SQL para insertar un producto
        sql = "INSERT INTO productos (nombre) VALUES (%s)"

        # Guarda el nombre del producto en una tupla
        valores = (producto,)

        # Ejecuta la consulta SQL con el valor ingresado
        cursor.execute(sql, valores)

        # Guarda definitivamente el cambio en la base de datos
        conexion.commit()

        # Muestra mensaje de confirmación
        print(f"\n Producto '{producto}' agregado correctamente.\n")

    # Si el usuario no escribió nada
    else:

        # Muestra advertencia
        print("\n⚠ No puede ingresar un producto vacío.\n")

    # Cierra el cursor
    cursor.close()

    # Cierra la conexión con la base de datos
    conexion.close()


# Define una función para eliminar productos
def eliminar_producto():

    # Crea una conexión con la base de datos
    conexion = obtener_conexion()

    # Crea un cursor para ejecutar instrucciones SQL
    cursor = conexion.cursor()

    # Solicita el nombre del producto que se desea eliminar
    producto = input("Ingrese el nombre del producto a eliminar: ").strip()

    # Prepara la consulta SQL para eliminar el producto por nombre
    sql = "DELETE FROM productos WHERE nombre = %s"

    # Guarda el nombre del producto en una tupla
    valores = (producto,)

    # Ejecuta la consulta SQL
    cursor.execute(sql, valores)

    # Guarda definitivamente el cambio en la base de datos
    conexion.commit()

    # Verifica si se eliminó al menos un registro
    if cursor.rowcount > 0:

        # Muestra mensaje si el producto fue eliminado
        print(f"\n🗑 Producto '{producto}' eliminado correctamente.\n")

    # Si no se eliminó ningún registro
    else:

        # Muestra mensaje indicando que el producto no existe
        print(f"\n⚠ El libro '{producto}' no existe.\n")

    # Cierra el cursor
    cursor.close()

    # Cierra la conexión con la base de datos
    conexion.close()
# Define el menú para el administrador
def menu_administrador():

    # Inicia un bucle para mostrar el menú repetidamente
    while True:

        # Muestra el título del menú administrador
        print("===== MENÚ ADMINISTRADOR =====")

        # Muestra la opción para agregar productos
        print("1. Agregar un producto")

        # Muestra la opción para eliminar productos
        print("2. Eliminar un producto")

        # Muestra la opción para mostrar productos
        print("3. Mostrar catálogo de productos")

        # Muestra la opción para salir
        print("4. Salir")

        # Solicita al usuario una opción
        opcion = input("Seleccione una opción: ")

        # Si el usuario elige la opción 1
        if opcion == "1":

            # Llama a la función agregar_producto
            agregar_producto()

        # Si el usuario elige la opción 2
        elif opcion == "2":

            # Llama a la función eliminar_producto
            eliminar_producto()

        # Si el usuario elige la opción 3
        elif opcion == "3":

            # Llama a la función mostrar_productos
            mostrar_productos()

        # Si el usuario elige la opción 4
        elif opcion == "4":

            # Muestra mensaje de despedida
            print("\n Gracias por usar el sistema.")

            # Rompe el bucle y sale del menú
            break

        # Si el usuario escribe una opción incorrecta
        else:

            # Muestra mensaje de error
            print("\n Opción inválida.\n")
# Define el menú para el usuario normal
def menu_usuario():

    # Inicia un bucle para mostrar el menú repetidamente
    while True:

        # Muestra el título del menú usuario
        print("===== MENÚ USUARIO =====")

        # Muestra la opción para ver productos
        print("1. Mostrar catálogo de productos")

        # Muestra la opción para salir
        print("2. Salir")

        # Solicita al usuario una opción
        opcion = input("Seleccione una opción: ")

        # Si el usuario elige la opción 1
        if opcion == "1":

            # Llama a la función mostrar_productos
            mostrar_productos()

        # Si el usuario elige la opción 2
        elif opcion == "2":

            # Muestra mensaje de despedida
            print("\n Gracias por usar el sistema.")

            # Rompe el bucle y sale del menú
            break

        # Si el usuario escribe una opción incorrecta
        else:

            # Muestra mensaje de error
            print("\n Opción inválida.\n")