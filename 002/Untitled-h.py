lista = [2, "Hola", 3.5, 3.5, True,]

lista[3] = [False, 5, "Adiós"]

print(lista)

lista.append("Nuevo elemento")

print(lista)

print(lista.count(3.5))

print(lista.index(3.5))