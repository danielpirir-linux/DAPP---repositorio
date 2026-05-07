#Funciones en python
#DAPP

import pyfiglet
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTGREEN_EX)
result = pyfiglet.figlet_format("Daniel Alfonso Pirir Perez", font="shadow")
print(result)

#Funcion para calcular horas totales trabajadas
def calcular_horas_totales(lunes, martes, miercoles, jueves, viernes):
    #Suma las horas de cada día y guarda en la variable local
    total = lunes + martes + miercoles + jueves + viernes
    return total # Devuelve la suma

# Solicitamos hporas trabajadas por cada día de lunes a viernes
lunes = float(input(" ️‍⚧️ Ingrese las horas trabajadas el lunes: "))
martes = float(input("🍄 Ingrese las horas trabajadas el martes: "))
miercoles = float (input("🦀 Ingrese las horas trabajadas el miércoles"))
jueves = float(input("🧀 Ingree las horas trabajadas el jueves"))
viernes = float(input("🎷 Ingrese las horas trabajadas el viernes"))

#Llamamos a la funcion con los datos ingresados
total_semana = calcular_horas_totales(lunes, martes, miercoles, jueves, viernes)

#Mostramos el total de horas al usuario
print(" Total de horas trabajadas en la semana: ", total_semana)
