numerillos = [10, 20, 30, 40, 50, 60, 70]
def buscarNum():
    num = int(input("Ingrese un número para buscar: "))
    if num in numerillos:
        print(f"El número {num} se encuentra en la lista.")
    else:
        print(f"El número {num} no se encuentra en la lista.")