def mostrar_menu():
    print("1. Alimentos")
    print("2. Ropa")
    print("3. Electronica")
    print("4. Hogar")
    print("5. Salir")


while True:
    mostrar_menu()
    precio=float(input("Ingrese el precio del producto: "))
    categoria=input("Ingrese la categoria del producto: ")

    if categoria == "5":
        print("¡Gracias por usar el sistema! Saliendo...")
        break 

    if categoria == "1":
        precioF = precio - (precio * 0.05)
        print(f"El valor a pagar es: {precioF}")
    elif categoria == "2":
        precioF = precio - (precio * 0.10)
        print(f"El valor a pagar es: {precioF}")
    elif categoria == "3":
        precioF = precio - (precio* 0.15)
        print(f"El valor a pagar es: {precioF}")
    elif categoria == "4":
        precioF = precio - (precio * 0.08)
        print(f"El valor a pagar es: {precioF}")
    else:
        print("Categoría no válida. Intente de nuevo.")




