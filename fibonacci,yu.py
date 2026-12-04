cantidad = int(input("Ingresa la cantidad de números: "))

a = 0
b = 1

for i in range(cantidad):
    print(a)
    a, b = b, a + b
    