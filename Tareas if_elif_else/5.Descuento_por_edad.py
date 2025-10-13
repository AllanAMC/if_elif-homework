print("-"*75)
print("Este programa verificara si usted es apto\npara ingresar al cine y si aplica para el descuento")
print("-"*75)

edad = int(input("Ingrese su edad: "))
if edad >= 60:
    print("Perfecto, puede entrar con un descuento de 50%. ")
elif edad >= 18:
    print("Puede entrar.")
elif edad <= 18:
    print("Para ingresar, debe estar junto a un adulto.")
