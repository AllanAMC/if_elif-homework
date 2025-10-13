print("-"*75)
print("Este programa verificara si el usuario es mayor\nde edad ingresando su edad")
print("-"*75)

edad = int(input("Ingrese su edad por favor: "))
if edad <= 0:
    print("Edad no puede ser negativa o cero")
elif edad >= 18:
    print("Perfecto, usted es mayor de edad.")
elif edad < 18:
    print("Usted es menor de edad.")
else:
    print("Entrada invalida")
