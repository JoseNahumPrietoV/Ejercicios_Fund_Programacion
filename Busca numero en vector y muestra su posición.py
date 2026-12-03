# Definimos la función que recibe el vector y el número a buscar
def busca_num(vector, numero_buscado):
  for posicion, valor in enumerate(vector):
    if valor == numero_buscado:
      return posicion  # Devuelve la posición y termina la función
  return -1  # Devuelve -1 si termina de revisar y no lo encuentra


# --- Uso del programa ---
mi_vector = [15, 8, 42, 4, 23, 16]
numero = int(input("Ingresa el número que deseas buscar: "))

# Llamamos a la función y guardamos el resultado
resultado = busca_num(mi_vector, numero)

# Mostramos el mensaje según lo que devolvió la función
if resultado != -1:
  print(f"El número {numero} está en la posición: {resultado}")
else:
  print(f"El número {numero} no se encuentra en el vector.")