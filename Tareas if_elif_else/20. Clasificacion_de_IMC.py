print("-"*75)
print("Este programa clasificara el IMC dependiendo de\nlos valores ingresados")
print("-"*75)

peso = float(input("Ingrese su peso: "))
altura = float(input("Ingrese su altura: "))

imc = peso / (altura ** 2)

if imc < 18.5:
    print("Tiene bajo peso.")
elif imc < 25:
    print("Tiene peso normal.")
elif imc < 30:
    print("Tiene sobrepeso.")
else:
    print("Tiene obesidad.")
