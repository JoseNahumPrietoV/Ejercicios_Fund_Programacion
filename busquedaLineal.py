def busqueda_Lineal(arr,objetivo):
    for i in range(len(arr)):
        if arr[i] == objetivo:
            return i
    return -1

numeros = [10, 20, 30, 40, 50]
resultado = busqueda_Lineal(numeros,30)

if resultado != -1:
    print(f"elemento encontrado en la posicion: {resultado}")
else:
    print("elemento no encontrado")
    