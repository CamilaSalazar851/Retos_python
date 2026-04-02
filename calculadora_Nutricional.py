proteina= (float(input("Ingrese en la cantidad en gramos de proteina que consumes: ")))
carbohidrato=(float(input("Ingrese en la cantidad en gramos de carbohidrato que consumes: ")))
grasa = (float(input("Ingrese en la cantidad en gramos de grasa que consumes: ")))

resultado1 = (proteina * 4)
resultado2 = (carbohidrato * 4)
resultado3 = (grasa * 9)

caloria_total = resultado1 + resultado2 + resultado3

print(f"El total de calorías de la receta es: {caloria_total} ") 