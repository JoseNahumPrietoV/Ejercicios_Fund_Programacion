# Ejercicio 7:
# Solicitar al usuario que ingrese una frase y luego imprimir la cantidad de
# vocales que se encuentran en dicha frase.

frase = input("Ingresa una frase: ").lower()
vocales = "aeiouáéíóú"
contador = 0

for letra in frase:
    if letra in vocales:
        contador += 1

print(f"La cantidad total de vocales en la frase es: {contador}")
