##solicitar al usuario que ingrese una frase y luego imprimir la cantidad la cantidad de vocales de dicha frase
#programa 7
print ("Programa 7")
contador_unico = 0
frase=input ("Ingrese una linea de texto:")
vocal = "aeiouáéíóú"  
for letra in frase.lower():
    if letra in vocal:
        contador_unico=contador_unico+1 
print ("El numero de vocales en la frase es:") 
print (contador_unico)
