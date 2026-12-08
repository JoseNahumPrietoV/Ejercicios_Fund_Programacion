frase = input("Ingresa una frase: ")

contador = 0

for letra in frase.lower():
    if letra in "aeiou":
        contador = contador + 1

print("La cantidad de vocales es:", contador)