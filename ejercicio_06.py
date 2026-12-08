# Ejercicio 6:
# Solicitar al usuario que ingrese una frase y luego imprimir un listado de las
# vocales que aparecen en esa frase (sin repetirlas).

frase = input("Ingresa una frase: ").lower()
vocales = "aeiouáéíóú"
encontradas = []

for letra in frase:
    if letra in vocales and letra not in encontradas:
        encontradas.append(letra)

print("Vocales que aparecen en la frase (sin repetir):", ", ".join(encontradas))
