#Funciones en python
#DAPP

import pyfiglet
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTGREEN_EX)
result = pyfiglet.figlet_format("Daniel Alfonso Pirir Perez", font="shadow")
print(result)

#Funmcion que genera un correo institucional con formato con formato nombre.apellido@dominio
def generar_correo(nombre, apellido, dominio):
    #Conviertye todo a minusculas y construye el correo
    correo = nombre.lower() + "." + apellido.lower() + "@" +dominio.lower()
    return correo #Devuelve el coreo final

#Solicitamos datos al usuario
nombre = input("🪺 Ingrese su nombre: ")
apellido = input("🍌 Ingree su apellido: ")
dominio = input("🌽 Ingrese el dominio de la empresa( ej: empresa.com): ")

#generamos el correo usando la funcion
correo_final = generar_correo(nombre, apellido, dominio)

#mostramos el correo resultante
print("🍤 Su correo institucional es: ", correo_final)