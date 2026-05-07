#Funciones en python
#DAPP

import pyfiglet
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTGREEN_EX)
result = pyfiglet.figlet_format("Daniel Alfonso Pirir Perez", font="shadow")
print(result)

#Funcion para mostrar una lista de tareas asignadas
def mostrar_tareas(t1, t2, t3, t4):
    # Une cada tarea en formato de lista
    resumen = "🪨 Tareas asignadas: \n-" + t1 + "\n- " + t2 + "\n- " + t3 + "\n- " +t4
    return resumen #Devuelve el resumen completo

#Soliticamos al usuario coatro tareas
tarea1 = input("🍣Ingrese tarea 1: ")
tarea2 = input("🏤 Ingrese tarea 2: ")
tarea3 = input("🌋 Ingrese tarea 3: ")
tarea4 = input("🕋 Ingrese tarea 4: ")

#Obtener el resumen usando la funcion
resultado = mostrar_tareas(tarea1, tarea2, tarea3, tarea4)

#Mostramos las tareas
print("🪨 Resumen de tareas: \n " + resultado)