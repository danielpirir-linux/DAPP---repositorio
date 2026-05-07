#Funciones en python
#DAPP

import pyfiglet
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTGREEN_EX)
result = pyfiglet.figlet_format("Daniel Alfonso Pirir Perez", font="shadow")
print(result)

inventario = []

#Mensaje de bienvenida
print(" 🧰 Bienvenido al Sistema de Gestion de Ferreteria\n")

#Bucle principal
while True:
# Mostrar4 el menu de opciones
    print("Seleccione una opcion: ")
    print("🔧 1. Agregar producto")
    print("🔩 2. Eliminar producto")
    print("⚙ 3. Mostrar producto")
    print("🗜 4. Salir producto")

    #Captura opcion del usuario
    opcion = input("🪚 Ingrese el número de la opcion deseada: ")

    if opcion == "1":
        producto = input("🔗 Ingrese el nombre del producto a agregar: ").strip()
        inventario.append(producto)
        print(f"🪝 Producto '{producto}' agregado al inventario.\n")

    elif opcion == "2":
        producto = input("🪛 Ingrese el nombre del producto a eliminar: ").strip()
        if producto in inventario:
            inventario.remove(producto)
            print(f"⛓ Producto '{producto}' eliminado del inventario.\n")
        else:
            print(f"🦯 El proiducto '{producto}' no se encuentra en el inventario.\n")

    elif opcion == "3":
        if len(inventario) == 0:
            print("El inventario actual: ")
            for i, producto in enumerate(inventario, start=1):
                print(f"{i}.{producto}")
                print()

    elif opcion == "4":
        print("Gracias por usar el sistema de ferreteria. ¡Hasta Pronto!")
        break
    else:
        print("🧰 Opcion inválida, Ingrese un número del 1 al 4.\n")