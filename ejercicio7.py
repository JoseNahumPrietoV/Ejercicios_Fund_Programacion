frase = input("ingresa una frase:").lower()
contador = 0

for letra in frase:
    if letra in "aeiou":
        contador = contador + 1

print("cantidad de vocales:", contador)
