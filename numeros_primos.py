while True:
    entrada = input("Ingrese un número ENTERO POSITIVO (o 'salir' para terminar): ")

    if entrada.lower() == 'salir':
        print("¡Hasta luego!")
        break

    try:
        numero = int(entrada)
        if numero < 1:
            print("Error: El número debe ser un entero positivo (mayor a 0).")
            continue
    except ValueError:
        print("Error: Entrada no válida. Por favor, ingrese un número entero.")
        continue
    divisores = []

    for i in range(1, numero + 1):
        if numero % i == 0:
            divisores.append(i)

    if len(divisores) == 2:
        print(f"El número {numero} es PRIMO.")

    else:
        print(f"El número {numero} NO es primo.")
       
        print(f"Sus divisores son: {divisores}")
    