Algoritmo Division
    Definir num1, num2, resultado Como Real
	
    Escribir "Ingresa el primer numero:"
    Leer num1
	
    Escribir "Ingresa el segundo numero:"
    Leer num2
	
    Si num2 <> 0 Entonces
        resultado <- num1 / num2
        Escribir "La division es: ", resultado
    SiNo
        Escribir "Error: No se puede dividir entre cero"
    FinSi
FinAlgoritmo
