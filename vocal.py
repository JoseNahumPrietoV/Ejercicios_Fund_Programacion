frase = input("Ingresa una frase: ").lower()
vocales = "aeiou"

for vocal in vocales:
    if vocal in frase:
        print(vocal)
        