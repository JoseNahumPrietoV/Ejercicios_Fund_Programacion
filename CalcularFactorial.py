numero = int(input("Ingresa un número: "))
factorial = 1

for numeros in range(1, numero + 1):
    factorial = factorial * numeros

print("El factorial es: ", factorial)