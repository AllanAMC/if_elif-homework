print("-"*75)
print("""Este programa calcula el impuesto aplicado
segun el salario mensual ingresado.""")
print("-"*75)

salario = int(input("Ingrese el salario: "))

if salario < 10000:
    print(f"Su salario es: {salario}. Sin impuestos.")
elif salario <= 30000:
    impuestos = salario * 0.10
    salarioI = salario - impuestos
    print(
        f"Los impuestos son {impuestos}\nSu salario es {salarioI:g} Con impuestos del 10%")
elif salario > 30000:
    impuestos = salario * 0.20
    salarioI = salario - impuestos
    print(
        f"Los impuestos son {impuestos}\nSu salario es {salarioI:g} Con 20% de impuestos")
