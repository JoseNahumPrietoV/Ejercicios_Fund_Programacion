def busqueda_lineal(arr, objetivo):
    resultados = []
    posic_resultados = []
    for i in arr:
        if i > objetivo:
            resultados.append(i)

    return resultados

numeros = [3, 7, 1, 29, 50, 43, 32, 98, 65, 10, 76, 34, 2]
resultado = busqueda_lineal(numeros,60)

if resultado != -1:
    print("elementos encontrados mayores a 60: ", resultado)
else:
    print("elemento no encontrado")
