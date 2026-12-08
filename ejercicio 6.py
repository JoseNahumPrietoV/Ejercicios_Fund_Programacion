frase = input("Ingresa una frase: ")

vocales = "aeiou"

for vocal in vocales:
    if vocal in frase.lower():
        print(vocal)