# Práctica 6: Solicitar una frase e imprimir las vocales que aparecen sin repetirlas
frase = input("Ingresa una frase: ")

vocales = "aeiou"

for letra in vocales:
    if letra in frase.lower():
        print(letra)
