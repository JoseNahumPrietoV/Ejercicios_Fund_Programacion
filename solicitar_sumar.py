cantidad = int(input("Ingrese la cantidad de numeros: "))
suma = 0

for i in range(cantidad):
    num = int(input("ingrese un numero: "))
    suma+=num
print("La suma total es:", suma)