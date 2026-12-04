Algoritmo Triangulo
	Definir a, b, c Como Entero;
	
	Escribir "Ingrese el primer angulo: " ;
	Leer a;
    Escribir "Ingrese el segundo angulo: " ;
	Leer b;
	Escribir "Ingrese el tercer angulo: " ;
	Leer c;
	
	//verificar que la suma de los angulos sea 180
	Si (a + b + c <> 180) Entonces
		Escribir "Error" ;
	SiNo
		Si (a = b Y b = c) Entonces
			Escribir "Equilatero"
		Sino
			Si ((a = b Y b <> c) O (b = c Y c <> a) O (a = c Y c <> b)) Entonces
				Escribir "Isosceles" ;
			Sino
				Escribir "Escaleno" ;
				
			FinSi
		FinSi
	FinSi
	
FinAlgoritmo
