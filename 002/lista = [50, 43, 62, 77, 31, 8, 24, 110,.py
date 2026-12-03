numeros = [10, 25, 8, 40, 15, 30, 5, 20, 35, 50]

buscar = int(input("¿Qué número deseas buscar? "))

for i in range(len(numeros)):
    if numeros[i] == buscar:
        print(f"El número {buscar} se encuentra en el índice: ", i)
        print(f"El número {buscar} se encuentra en la posición: ", i + 1)
        break
else:
    print(f"El número {buscar} no se encuentra en la lista.")