# bisq

import pyfiglet
from colorama import init, Fore, Style

from login import iniciar_sesion

init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.BLUE + titulo + Style.RESET_ALL)

# --------------------------------------------------------------

# Importa los menús desde el archivo ferreteria.py
from ferreteria import menu_administrador,menu_usuario

# Ejecuta el login y guarda el rol del usuario
rol = iniciar_sesion()

# Verifica si el rol es administrador
if rol == "administrador":
    # Muestra el menú con todas las opciones
    menu_administrador()
    
# Verifica si el rol es usuario normal
elif rol == "usuario":

    # Muestra el menú limitado del usuario normal
    menu_usuario()

# Si el rol no coincide con ninguno de los anteriores
else:

    # Muestra mensaje de error
    print("Rol no reconocido.")