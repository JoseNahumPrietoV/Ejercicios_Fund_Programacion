cantidad = int(input("¿Cuántos terminos deseas mostrar? "))
a = 0
b = 1

for numeros in range(cantidad):
    print(a)

    siguiente = a + b

    a = b
    b = siguiente
    