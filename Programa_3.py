#Funciones en python
#DAPP

import pyfiglet
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTGREEN_EX)
result = pyfiglet.figlet_format("Daniel Alfonso Pirir Perez", font="shadow")
print(result)

#Funcion que calcula el pago total multiplicando horas x tarifa
def calcular_pago(horas, tarifa):
    total = horas * tarifa #Realiza el cálculo
    return total #Devuelve el pago calculado

#Solicitamos cantidad de horas trabajadas
horas = float(input("🥭 Ingrese cantidad de horas trabajadas: "))

#Solicitamos tarifa por hora
tarifa = float(input("🍎 Ingrese tarifa por hora: "))

#Llamamos a la función para obtener el pago total
pago = calcular_pago(horas, tarifa)

#Mostramos el pago total al usuario
print("🌶 El pago total es: Q ", pago)