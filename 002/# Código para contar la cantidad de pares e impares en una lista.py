# Código para contar la cantidad de números pares e impares en una lista
numeros = [5, 4, 6, 7, 3, 8, 2, 1, 9, 0]

pares = 0
impares = 0

for i in numeros:
    if i % 2 == 0:
        pares = pares + 1
    else:
        impares = impares + 1

print("Cantidad de pares: ", pares)
print("Cantidad de impares: ", impares)