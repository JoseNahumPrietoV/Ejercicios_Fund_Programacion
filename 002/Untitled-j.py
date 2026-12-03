print("¿Sigue", [0, 1, 1, 2, 3, 5, 8], "la sucesión de Fibonacci?", sep=" Separador ", end=" Respuesta: ")
print("No lo sé", "No me importa.", sep=" y ", end=" Por último, ")
print("Adiós", "Hasta luego", sep=" y ", end=".\n")
print("Hola de nuevo.")

print("-"*70) # Separador en la terminal

#  Prácticar funciones con def

def mi_funcion(parametro1, parametro2):
    resultado = parametro1 + parametro2
print(mi_funcion(parametro2=5, parametro1=10)) # Devuelve None (NoneType).
print(type(mi_funcion(parametro2=5, parametro1=10))) # Devuelve <class 'NoneType'>.

def mi_funcion2(parametro1, parametro2):
    resultado = parametro1 - parametro2
    return resultado
print(mi_funcion2(parametro1=5, parametro2=10)) # Devolverá el resultado de la resta.

def mi_funcion3(parametro1=10, parametro2=20):
    return parametro1 * parametro2 # Podemos devolver directamente el resultado de la multiplicación sin necesidad de almacenarlo en una variable.
print(mi_funcion3()) # Devolverá el resultado de la multiplicación.

def mi_funcion4(parametro1=3, parametro2=2):
    return parametro1 / parametro2
print(mi_funcion4(parametro1=10, parametro2=5)) # Generará un error de sintaxis, ya que no podemos mezclar argumentos posicionales y keyword arguments en la llamada a la función. La forma correcta sería: print(mi_funcion4(10, 5)) o print(mi_funcion4(parametro1=10, parametro2=5)).

variable = 10
def mi_funcion5():
    global variable # Indicamos que queremos usar la variable global "variable" en lugar de crear una nueva variable local con el mismo nombre.
    variable += 5
    return variable
print(mi_funcion5()) # Devolverá 15.

variable2 = 10
def mi_funcion6():
    global variable2
    variable2 = 5 # Esta variable es local a la función y no afecta a la variable global "variable2".
    print(variable2) # Devolverá 5.
    return variable2
print(mi_funcion6()) # Devolverá 5.
print(variable2)