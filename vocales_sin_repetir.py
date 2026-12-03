texto=input("escriba un texto: ")
vocales=""

for letra in texto.lower():
    if letra in "aeiou" and letra not in vocales:
        vocales+=letra
print("vocales: ", vocales)