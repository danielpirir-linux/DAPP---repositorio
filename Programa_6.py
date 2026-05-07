#Funciones en python
#DAPP

import pyfiglet
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTGREEN_EX)
result = pyfiglet.figlet_format("Daniel Alfonso Pirir Perez", font="shadow")
print(result)

menu = []

#Mostrar mensaje de bienvenida
print(" Bienvenido al Sistema de Menu de Restaurante\n")

#Iniciamos un bucle infinito que solo se romperá cuando el usuario elija salir
while True:
# Mostramos las opciones del menú principal
    print("\n Seleccione una opción: ")
    print("🥩 1. Agregar un plato")
    print("🍔 2. Eliminar un plato")
    print("🍟 3. Mostrar el menú actual")
    print("🥪 4. Salir")

    #Solicitamos al usuario que ingrese su opcion
    opcion = input("🌭 Ingrese el número de la opción deseada: ")

    #Opcion 1: Agregar un plato
    if opcion == "1":
        nuevo_plato = input("🌯 Ingrese el nombre del plato a agregar: ").strip()
        menu.append(nuevo_plato)
        print(f" 🥫 Plato'{nuevo_plato}' agregado correctamente al menú.")

    #Opcion 2: Eliminar un plato
    elif opcion == "2":
        eliminar_plato = input("🍧 Ingrese el nombre del plato a eliminar: ").strip()
        if eliminar_plato in menu:
            menu.remove(eliminar_plato)
            print(f" 🍪 El plato '{eliminar_plato}' eliminado del menú. ")
        else:
            print(f" 🎂 El plato '{eliminar_plato}' no se encuentra en el menú")

# Opcion 3: Mostrar el menú actual
    elif opcion == "3":
        if len(menu) == 0:
            print("🥡 El menu está vacio. No hay platos registrados. ")
        else:
            print("\n Menú del restaurante: ")
            for idx, plato in enumerate(menu, start=1):
                print(f"{idx}. {plato}")

#opcion 4: Salir del programa
    elif opcion == "4":
        print("🥡 Gracias por usar el sistema, ¡Hasta Pronto!")
        break

    else:
        print("Opcion inválida. Por favot ingrese un número del 1 al 4")
