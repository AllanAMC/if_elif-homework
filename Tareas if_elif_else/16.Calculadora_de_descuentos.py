print("-"*75)
print("Este programa calculara el descuento dependiendo\ndel precio ingresado")
print("-"*75)

precio = int(input("Ingrese el precio: "))

if precio >= 0 and precio < 50:
    print(f"No tienes descuentos, el precio es {precio}")
elif precio >= 50 and precio <= 100:
    descuento = precio * 0.05
    precio_f = precio - descuento
    print(f"Tienes un descuento del 5%, el precio es {precio_f}")
else:
    descuento = precio * 0.10
    precio_f = precio - descuento
    print(f"Tienes un descuento del 10%, tu precio es de {precio_f}")
