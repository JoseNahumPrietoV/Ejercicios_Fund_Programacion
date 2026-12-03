#solicitar al usuario que ingrese una frase y luego imprimir un listado de las vocales de la frase
#Programa 6
print ("programa 6")
frase=input ("Ingrese una linea de texto:")
vocal = "aeiouáéíóú"  
vocales_vistas = set() 
for letra in frase.lower():
    if letra in vocal and letra not in vocales_vistas:
        print(f"Vocal encontrada: {letra}")
        vocales_vistas.add(letra)