producto= {'nombre': 'Laptop', 'precio': 1000, 'cantidad': 5}

try:
    medidas = producto['Medidas']  # Intentamos acceder a la clave 'Medidas'
    print("Medidas del producto:", medidas) #Esto generará un error KeyError porque la clave 'Medidas' no existe en el diccionario
except KeyError:
    print("El producto no muestra las medidas especificadas.")