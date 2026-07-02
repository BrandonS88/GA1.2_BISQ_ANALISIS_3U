# importa la función obtener_conexion desde el archivo conexion.py
from conexion import obtener_conexion

import pyfiglet
from colorama import init, Fore, Back, Style

init()


# define una función llamada iniciar_sesion
def iniciar_sesion():
    # crea una conexión con la base de datos
    conexion = obtener_conexion()
    # crea un cursor para ejecutar instrucciones SQL
    cursor = conexion.cursor()

    # muestra el título del login
    print("===== INICIO DE SESIÓN =====")
    # inicia un bucle que se repetirá hasta que el usuario ingrese datos correctos
    while True:
        # solicita el nombre de usuario
        usuario = input("Usuario: ")
        # solicita la contraseña del usuario
        contraseña = input("Contraseña: ")
        # consulta SQL que busca el rol del usuario si el usuario y contraseña coinciden
        sql = "SELECT rol FROM usuarios WHERE usuario = %s AND contraseña = %s"
        # guarda los valores que se enviarán a la consulta SQL
        valores = (usuario, contraseña)
        # ejecuta la consulta SQL con los valores ingresados por el usuario
        cursor.execute(sql, valores)
        # obtiene un solo resultado de la consulta
        resultado = cursor.fetchone()
        # verifica si se encontró un usuario válido
        if resultado:
            # guarda el rol encontrado en la variable rol
            rol = resultado[0]
            # muestra un mensaje de bienvenida con el nombre del usuario
            print(f"\n Bienvenido {usuario}")

            # muestra el rol del usuario
            print(f" Rol: {rol}\n")

            # cierra el cursor
            cursor.close()

            # cierra la conexión con la base de datos
            conexion.close()

            # devuelve el rol para que main.py sepa qué menú mostrar
            return rol

        # si no se encontró usuario, muestra mensaje de error
        else:

            # Informa que los datos son incorrectos
            print("\n Usuario o contraseña incorrectos. Intente nuevamente.\n")