cantidad = int(input("Cuantos numeros deseas mostrar: "))

a = 0
b = 1

for i in range(cantidad):
    print(a)
    siguiente = a + b
    a = b
    b = siguiente