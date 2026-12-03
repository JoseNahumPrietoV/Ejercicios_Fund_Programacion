def mezcla(lista):
    
    if len(lista) <= 1:
        return lista

    mitad = len(lista) // 2
    izquierda_lista = lista[:mitad]
    derecha_lista = lista[mitad:]

    izquierda = mezcla(izquierda_lista)
    derecha = mezcla(derecha_lista)

    return combinar(izquierda, derecha)

def combinar(izquierda, derecha):
    resultado = []

    while izquierda and derecha:
        if izquierda[0] < derecha[0]:
            resultado.append(izquierda.pop(0))
        else:
            resultado.append(derecha.pop(0))

    resultado.extend(izquierda)
    resultado.extend(derecha)

    return resultado

n = int(input("Ingresa la cantidad de numeros que tendra la lista: "))
numeros = []

for i in range(n):
    numeros.append(int(input("ingresa un numero a la lista: ")))

numeros_ordenados = mezcla(numeros)

print("Numeros Ordenados: ", numeros_ordenados)