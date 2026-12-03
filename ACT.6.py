frase = input("Ingrese una frase: ")

vocales = "aeiouAEIOU"

for letra in frase:
    if letra in vocales :
        print(letra)
