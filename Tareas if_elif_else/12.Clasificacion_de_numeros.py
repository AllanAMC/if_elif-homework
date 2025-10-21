print("-"*75)
print("Este programa verificara y clasificara\nlos numeros ingresados")
print("-"*75)

n1 = int(input("Ingresa primer numero: "))
n2 = int(input("Ingresa segundo numero: "))
n3 = int(input("Ingresa tercer numero: "))

if n1 == 0 or n2 == 0 or n3 == 0:
    print("Hay ceros.")
elif n1 > 0 and n2 > 0 and n3 > 0:
    print("Todos los numeros son positivos.")
elif n1 < 0 and n2 < 0 and n3 < 0:
    print("Todos los numeros son negativos")
else:
    print("Los numeros son mixtos.")
