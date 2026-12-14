0. Cualquier cosa positiva es mejor que nada negativo
Crea un script que asigne un número entero aleatorio a una variable llamada number. Copia la siguiente línea exactamente como está, después de la línea shebang.

number = __import__('random').randint(-10, 10)
La línea anterior asignará un número entero aleatorio entre -10 y 10 a la variable number. No necesitas enfocarte en esto todavía.

Usando sentencias condicionales, imprime:

<number> is positive si el número es mayor que 0
<number> is zero si el número es igual a 0
<number> is negative si el número es menor que 0
Ejemplo:

spam@camelot:~/$ ./positive_or_negative.py 
-4 is negative
spam@camelot:~/$ ./positive_or_negative.py 
0 is zero
spam@camelot:~/$ ./positive_or_negative.py 
-3 is negative
spam@camelot:~/$ ./positive_or_negative.py 
-10 is negative
spam@camelot:~/$ ./positive_or_negative.py 
10 is positive