frase = input("ingresa una frase:").lower() 
vocales = "abcdefghijknm" 

for letra in frase:
    if letra in "aeiou" and letra not in vocales:
        vocales = vocales + letra 

print("vocales encontradas:". vocales)

