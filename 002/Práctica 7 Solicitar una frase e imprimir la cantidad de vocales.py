# Práctica 7: Solicitar una frase e imprimir la cantidad de vocales
frase = input("Ingresa una frase: ")

contador = 0

for letra in frase.lower():
    if letra in "aeiouáéíóú":
        contador = contador + 1

print("Cantidad de vocales: ", contador)