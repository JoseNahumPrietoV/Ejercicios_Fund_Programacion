#Solicitar un año al usuario

n = int(input("Ingrese un año: "))

#Verificar condicion de año bisiesto
if n % 4 == 0 and (n % 100 != 0 or n % 400 == 0):
    print(f"El año {n} es bisiesto.")
else:
    print(f"El año {n} no es bisiesto.");

    print(n%4)
    print(n%100)
    print(n%400)