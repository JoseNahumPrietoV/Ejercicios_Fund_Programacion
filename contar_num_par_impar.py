def busqueda_Par_Impar(arr,):
    nums_par = []
    nums_impar = []
    for i in arr:
        if i % 2 == 0:
            nums_par.append(i)
        else:
            nums_impar.append(i)
    return nums_par, nums_impar
            

numeros = [10, 25, 30, 45, 50, 65, 70, 85, 90, 105]
resultado_par, resultado_impar = busqueda_Par_Impar(numeros)
print(f"Numeros Par: {resultado_par}")
print(f"Numeros Impar: {resultado_impar}")
