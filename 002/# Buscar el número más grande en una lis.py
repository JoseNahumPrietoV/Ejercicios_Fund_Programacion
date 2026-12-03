# Buscar el número más grande en una lista de números desordenados
lista = [5, 4, 6, 7, 3, 8, 2, 1, 9, 0]

mayor = lista[0]

for numero in lista:
    if numero > mayor:
        mayor = numero

print(mayor)