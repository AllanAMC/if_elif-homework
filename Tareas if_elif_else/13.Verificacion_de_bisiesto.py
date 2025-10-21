print("-"*75)
print("Este programa validara si un año es\nbisiesto o no lo es.")
print("-"*75)

n = int(input("Ingrese el año: "))

if n % 400 == 0:
    print("Es bisiesto")
elif n % 100 == 0:
    print("No es bisiesto")
elif n % 4 == 0:
    print("Es bisiesto")
else:
    print("No es bisiesto")
