diccionario_mixto = {'entero': 5, 'flotante': 2.71, 'cadena': 'Hola Qué tal'}

clave_inexistente = 'booleano'

try:
    valor = diccionario_mixto['booleano']  # Intentando acceder a una clave que no existe en el diccionario_mixto
    print('Valor de "{}" en diccionario_mixto:'.format(clave_inexistente),valor)
    print(f'El valor de la clave "{clave_inexistente}" en diccionario_mixto es:',valor)
except KeyError:
    print('La clave "{}" no existe en el diccionario.'.format(clave_inexistente)) #Expresado con format(), que es una forma de formatear cadenas en Python.
    print(f'La clave "{clave_inexistente}" no existe en el diccionario.') #Expresado con f-string, que es otra forma de formatear cadenas en Python.