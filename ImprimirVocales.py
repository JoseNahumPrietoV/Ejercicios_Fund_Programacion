frase=input("Ingresa una frase: ")
vocales="aeiou"

for letra in vocales:
    if letra in frase.lower():
        print(letra)