cantidad = int(input("Cuantos numeros deseas ingresar: "))

suma = 0

for i in range(cantidad):
    num = float(input("Ingresa un numero: "))
    suma = suma + num

print("La suma total es:", suma)