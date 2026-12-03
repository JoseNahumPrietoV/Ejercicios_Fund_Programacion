#Escribir un algoritmo que realice la sucesion de fibonacci
#Programa 11
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        print(a, end=" ")
        a, b = b, a + b

print("Resultado de la sucesion de fibonacci")
fibonacci(15)