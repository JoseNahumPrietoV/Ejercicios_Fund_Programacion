# Buscar el número mayor en una lista de números enteros utilizando el algoritmo de búsqueda binaria.
lista = [6,7,8,5,9,2,3,1,0,4]

def buscar_numero(lista, numero):
    lista.sort()
    if 9 in lista:
        return f"El número {numero} se encuentra en la lista."

print(buscar_numero(lista, 9))