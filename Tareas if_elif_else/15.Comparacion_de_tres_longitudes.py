print("-"*75)
print("Este programa comparara si es posible que\nse pueda crear un triangulo")
print("-"*75)

n1 = int(input("Ingresa la primera longitud: "))
n2 = int(input("Ingresa la segunda longitud: "))
n3 = int(input("Ingresa la tercera longitud: "))

if n1 + n2 > n3 and n1 + n3 > n2 and n2 + n3 > n1:
    print("Se puede formar un triángulo")
else:
    print("No se puede formar un triángulo")
