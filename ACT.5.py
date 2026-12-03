cantidad = int(input("¿Cuantos numeros deseas ingresar? "))

suma = 0

for numero in range(cantidad):
    numero = int(input("Ingresa un numero: "))
    suma = numero + numero
print("La suma total es: ", suma)
