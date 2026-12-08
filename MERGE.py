f quicksort(lista):
    if len(lista) <= 1:
        return lista
    pivote = lista[len(lista) // 2]
    izq = [x for x in lista if x < pivote]
    centro = [x for x in lista if x == pivote]
    der = [x for x in lista if x > pivote]
    return quicksort(izq) + centro + quicksort(der)

datos = [34, 7, 23, 32, 5, 62]
print(quicksort(datos))  # [5, 7, 23, 32, 34, 62]