numero = int(input("Ingresa un número entero positivo: "))

if numero > 0:
    for i in range(numero, numero * 2):
        print(i)
else:
    print("Debes ingresar un número positivo.")