cantidad = int(input("Cuantos numeros deseas ingresar: "))

pares = 0
impares = 0

for i in range(cantidad):
    num = int(input("Ingresa un numero: "))

    if num % 2 == 0:
        pares = pares + 1
    else:
        impares = impares + 1

print("Cantidad de numeros pares:", pares)
print("Cantidad de numeros impares:", impares)