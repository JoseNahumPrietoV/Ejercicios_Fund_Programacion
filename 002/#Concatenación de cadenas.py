#Concatenación de cadenas

cadena = "Hola"
cadena_dos = "Mundo"

# Concatenación usando el operador +
cadena_concatenada = cadena + " " + cadena_dos #El espacio entre las palabras se agrega con " "
print(cadena_concatenada)  # Salida: Hola Mundo

#Concatenación usando cadenas de texto
print("Hola" + " " + "Mundo")  # Salida: Hola Mundo

#Concatenación usando f-strings (formato de cadena)
nombre = "Juan"
apellido = "Pérez"
print(f"Hola, {nombre} {apellido}")  # Salida: Hola, Juan Pérez

#Concatenación usando el método join()
palabras = ["Hola", "Mundo"]
cadena_join = " ".join(palabras)
print(cadena_join)  # Salida: Hola Mundo

#Concatenación usando el método format()
print("Hola, {} {}".format(nombre, apellido))  # Salida: Hola, Juan Pérez

#Indexación de cadenas y slicing
cadena_tres = "Hola Python :)"
print(cadena_tres[0])  # Salida: H
print(cadena_tres[6:12])  # Salida: Python

#Slicing con pasos
print(cadena_tres[::2])  # Salida: HlaPto:)

#Slicing con pasos negativos
print(cadena_tres[::-1])  # Salida: :) nohtyP aloH

#Slicing reemplazando caracteres
lista = [10, 20, 30, 40, 50]
lista[2] = 35
print(lista)  # Salida: [10, 20, 35, 40, 50]

#Slicing con pasos negativos y reemplazo de caracteres
lista_dos = [1, 2, 3, 4, 5]
lista_dos[-1:-4:-1] = [20, 30, 40]
print(lista_dos)  # Salida: [1, 2, 3, 40, 30, 20]

#Slicing reemplazando caracteres en cadenas
cadena_cuatro = "Hola Mundo"
cadena_cuatro = cadena_cuatro[:5] + "Python" # Salida: Hola Python
print(cadena_cuatro)

#[:5] significa que se toma la subcadena desde el inicio hasta el índice 5 (sin incluirlo), y luego se concatena con "Python".
#[5:] significa que se toma la subcadena desde el índice 5 hasta el final de la cadena.

cadena_cinco = "Python es divertido"
cadena_cinco = cadena_cinco[:10] + "genial" # Salida: Python es genial
print(cadena_cinco)
cadena_cinco = "Python es" + " " + cadena_cinco[10:] # Salida: Python es divertido
print(cadena_cinco)

palabra = "Hola"
lista_palabra = list(palabra) #"Hola" se convierte en ['H', 'o', 'l', 'a']
lista_palabra[2:] = ["v", "a"]
print(lista_palabra)  # Salida: ['H', 'o', 'v', 'a']
lista_palabra_unida = "".join(lista_palabra) #['H', 'o', 'v', 'a'] se convierte en "Hova"
print(lista_palabra_unida)  # Salida: Hova