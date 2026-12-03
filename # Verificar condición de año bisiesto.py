# Verificar condición de año bisiesto
n = int(input("Ingrese un año: "))
if (n % 4 == 0 and n % 100 != 0) or (n % 400 == 0):
    print(f"{n} es un año bisiesto.")
else:
    print(f"{n} no es un año bisiesto.")
    