#Funciones en python
#DAPP

import pyfiglet
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTGREEN_EX)
result = pyfiglet.figlet_format("Daniel Alfonso Pirir Perez", font="shadow")
print(result)

# FUncion para concatenar tres proyectos en una sola cadena
def concatenar_proyectos(p1, p2, p3):
    resultado = p1 + "|" + p2 + "|" + p3 #Separa con |
    return resultado #Devuelve la cadena combinada

#Solicitamos los nombres de tres proyectos
proyecto1 = input("🐝 Nombre del proyecto 1: ")
proyecto2 = input("🪱 Nombre del proyecto 2: ")
proyecto3 = input("🐜 Nombre del proyecto 3: ")

#Llamamos a la función para combinar los nombres
lista = concatenar_proyectos(proyecto1, proyecto2, proyecto3)

#Mostramos la lista de proyectos en una sola linea
print(" 🐞 Proyectos activos: ", lista)