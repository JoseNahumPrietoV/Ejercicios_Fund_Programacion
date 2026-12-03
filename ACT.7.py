frase = input("Ingrese una frase: ")

contador = 0

for letra in frase:
    if letra in "aeiouAEIOU":
        contador = contador + 1
        
print("Cantidad de vocales: ", contador)
