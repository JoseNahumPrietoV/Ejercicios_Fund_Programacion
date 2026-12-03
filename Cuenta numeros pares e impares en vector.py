  # cuenta numeros pares e impares en vector (array o arreglo)
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

pares = 0
impares = 0

for num in numeros:
    if num % 2 == 0:
        pares += 1
    else:
        impares += 1

print(f"Cantidad de números pares: {pares}")
print(f"Cantidad de números impares: {impares}")