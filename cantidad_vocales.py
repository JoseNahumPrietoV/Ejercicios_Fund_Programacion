texto=input("Escriba su texto: ")

for letra in texto.lower():
    if letra in "aeiou":
        contador+=1
print("cantidade de vocales: ", contador)