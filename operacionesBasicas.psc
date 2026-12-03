Algoritmo sin_titulo
	Definir a,b,c Como Entero;
	
	Escribir "Ingrese el primer angulo";
	Leer a;
	Escribir "Ingrese el segundo angulo";
	Leer b;
	Escribir "Ingrese el tercer angulo";
	Leer c;
	
	Si (a + b + c <> 180) Entonces
		Escribir "Error"
	SiNo
		Si (a = b Y b = c) Entonces
			Escribir "Triangulo Equilatero";
		SiNo
			SI ((a = b y b <> c) o (b = c Y c <> a) o (a = c Y c <> b)) Entonces
				Escribir "Triangulo Isoceles";
			SiNo
				Escribir "Triangulo Escaleno";
			FinSi
		FinSi
	FinSI

FinAlgoritmo
