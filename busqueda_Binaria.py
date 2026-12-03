def busqueda_Binaria(arr, objetivo):
    inicio = 0
    fin = len(arr) - 1
    
    while inicio <= fin:
        medio = (inicio + fin) // 2
        
        if arr[medio] == objetivo:
            return medio
        elif arr[medio] < objetivo:
            inicio = medio + 1
        else:
            fin = medio - 1
    return -1

numeros = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
resultado = busqueda_Binaria(numeros,60)

if resultado != -1:
    print("elemento encontrado en la posicion:", resultado)
else:
    print("elemento no encontrado")
