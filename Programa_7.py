#Funciones en python
#DAPP

import pyfiglet
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTGREEN_EX)
result = pyfiglet.figlet_format("Daniel Alfonso Pirir Perez", font="shadow")
print(result)

catalogo = []

#Muestra un mensaje de bienvenida
print("📚 Bienvenido al Sistema de Getión de Biblioteca \n")

#Bucle principal del sistema
while True:
    # Muestra el menú de opciones
    print("📔 Seleccione una opción")
    print("📕 1. Agregar un libro")
    print("📖 2. Eliminar un libro")
    print("📒 3. Mostrar catalogo de libros")
    print("💹 4. Salir")

    # Solicita la opción del usuario
    opcion = input("📙 Ingrese el número de la opción")

    #opcion 1:  Agregar Libro
    if opcion == "1":
        libro = input("📙 Ingrese el nombre del libro a agregar: ").strip()
        catalogo.append(libro)
        print(f"📘 Libro '{libro}' agregado al catálogo. \n")

    #Opcion 2: Eliminar Libro
    elif opcion == "2":
        libro = input("📃 Ingrese el nombre del libro a eliminar: ").strip()
        if libro in catalogo:
          catalogo.remove(libro)
          print(f"📜 Libro '{libro}' no se encuentra en el catálogo. \n")

    #Opcion 3: Mostrar catálogo
    elif opcion == "3":
        if len(catalogo) == 0:
            print("📖 El catalogo esta vacio. No hay libros registrados. \n")
        else:
            print("\n 📄 Catálogo de Libros: ")
            for i, libro in enumerate(catalogo, start=1):
                print(f"{i}. {libro}")
            print()

        #Opcion 4: Salir
    elif opcion == "4":
        print("G📓 racias por usar el sistema de biblioteca. ¡Hasta Pronto!")
        break

    #Opcion invalida
    else:
        print("📚 Opcion inválida. Ingrese un número del 1 al 4.\n")