print("-"*75)
print("""Este programa servira para verificar calificar 
las notas ingresadas""")
print("-"*75)

n1 = int(input("Ingrese la primera nota: "))
n2 = int(input("Ingrese la segunda nota: "))
n3 = int(input("Ingrese la tercera nota: "))
n4 = int(input("Ingrese la cuarta nota: "))


resultado = (n1 + n2 + n3 + n4) / 4

if resultado >= 90 and resultado <= 100:
    print(f"Tu calificacion es {resultado}, A Aprobado")
elif resultado >= 80 and resultado <= 89:
    print(f"Tu calificacion es {resultado}, B Aprobado")
elif resultado >= 70 and resultado <= 79:
    print(f"Tu calificacion es {resultado}, C Aprobado")
elif resultado >= 0 and resultado < 70:
    print(f"Tu calificacion es {resultado}, F Reprobado")
