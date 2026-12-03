#Encontrar el numero mayor 
numeros = [5, 12, 2, 33, 67, 4, 20, 90, 6, 53]
mayor = numeros[0]
for num in numeros:
    if num  > mayor:
        mayor=num
print ("Arreglo", numeros)
print("El numero menor se encuentra en la posicion")
print ("El numero mayor es:", mayor)