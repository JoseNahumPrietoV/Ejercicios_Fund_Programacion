Algoritmo geometria
	Definir a, b, c Como Entero
	
	Escribir "escribir el primer angulo"
	leer a
	Escribir "escribe el otro angulo"
	Leer b
	Escribir "escribir el otro angulo"
	Leer c
	
	// verificar que la suma de los angulos sea 180°
	si ( a + b + c <> 180 ) Entonces
		Escribir  "error"
	SiNo
		si ( a = b & b = c ) Entonces
			Escribir  "es un triangulo equilatero"
		SiNo
			si ( (a = b & b <> c) || ( b <> c & c <> a) || (a = c & c <> b )) Entonces
				Escribir  "es un triangulo isoceles"
			SiNo
				
			FinSi
		FinSi
	FinSi
	
	
FinAlgoritmo
