print("-"*75)
print("Este programa te ayudara a identificar que tipo\nde triangulo es segun sus longitudes")
print("-"*75)

l1 = int(input("Ingrese primera longitud: "))
l2 = int(input("Ingrese segunda longitud: "))
l3 = int(input("Ingrese tercera longitud: "))

if l1 == l2 and l2 == l3:
    print("Es un triangulo equilatero.")
elif l1 == l2 or l1 == l3 or l2 == l3:
    print("Es un triangulo isóceles.")
else:
    print("Es un triangulo escaleno.")
