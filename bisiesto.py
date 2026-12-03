# Solicitar un año al usuario
n int(input("Ingrese un año: "))

# Verificar condicion de año bisiesto
if n % 4 == 0 and (n % 100 != 0 or n % 400 == 0):
    print("Sí es bisiesto") # Sí, es bisiesto
else:
    print("No es bisiesto") # No, no es bisiesto

print(n%4)
print(n%100)
print(n%400)