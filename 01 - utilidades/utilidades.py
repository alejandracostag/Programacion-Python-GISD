

'''
INFORMACION DATOS

'''

'''
1. Conversor de criptomonedas
La primera tarea es muy sencilla: escribir una función que permita convertir de euros a bitcoins, y otra que haga el proceso inverso.

'''


# Convierte euros a bitcoins (1 bitcoin = 44570.17€)
EURO_BITCOIN_RATE = 44471.78
def euros_a_bitcoins(euros: int | float) -> int | float:
  convertido = ((float(euros))/EURO_BITCOIN_RATE)
  return round(convertido,2)
  
# Convierte bitcoins a euros 
def bitcoins_a_euros(usd: int | float) -> int | float:
  convertido = ((float(usd))*EURO_BITCOIN_RATE)
  return round(convertido,2)





'''
2. Contador de vocales
La siguiente funcionalidad consiste en obtener el número total de vocales que tiene un texto. 
Para simplificar el proceso, se recomienda usar el método lower3 de string para convertir el texto en minúsculas antes de realizar la cuenta.

'''

# Devuelve el número de vocales que tiene el texto dado
def contar_vocales(texto: str) -> int:
	minuscula: str = texto.lower()
	vocales: int = 0
	for i in minuscula:
		if i in 'aeiouáéíóú':
			vocales +=1		
	return vocales
  
  

'''
3. Detector de palíndromos
A continuación, se pide desarrollar una función que sea capaz de detectar si una palabra o frase es o no un palíndromo. 
Un palíndromo es una palabra o frase que se lee igual en un sentido que en otro (por ejemplo; Ana, rayar, kayak, 2002).

'''


# Detecta si un texto es palíndromo o no
def es_palindromo(texto: str) -> bool:
  minuscula: str = texto.lower()
  remplazado: str = minuscula.replace(" ", "")
  inversa: str = remplazado[::-1]
  if inversa == remplazado:
     return True
  else:
	  return False
 


'''
4. Detector de máximos de temperaturas
El objetivo de esta tarea es desarrollar una función que, dada una lista de temperaturas, sea capaz de obtener sólo las que superan cierto umbral. 

'''

#Detecta qué mediciones de temperatura han superado el umbral dado
def max_temperaturas(temperaturas: list[float], umbral: float) -> list[float]:
	superiores: list[float] = []
	for i in temperaturas:
		if i > umbral:
			superiores.append(i)
	return superiores



'''

5. Lista de la compra
En esta parte crearemos una versión muy simplificada de una lista de la compra, y veremos algunas operaciones básicas: 
añadir y borrar productos, comprobar el número de productos existentes y mostrar todos los productos.

'''


productos: list[str] = []

#Añade un producto a la lista
def insertar(producto: str) -> None:
  producto: str = producto 
  productos.append(producto)
   
#Borra el producto en el índice dado de lista de productos.
def borrar(numero: int) -> None:
    del productos[numero]
  

#Muestra la lista de productos con sus índices.
def mostrar_productos() -> None:
  if len(productos) == 0:
      print("No hay productos")
  else:
      for indice, producto in enumerate(productos):
          print(str(indice) + ':' + producto)

 
#Devuelve el número de productos.
def cantidad() -> int:
    return len(productos)
   



'''
7. Menú de selección
Hasta ahora, la única forma de utilizar las funcionalidades ha sido utilizando código Python. 
En este apartado vamos a hacer que nuestro módulo utilidades.py se pueda ejecutar de forma interactiva. 
Para ello, un menú interactivo para que el usuario pueda utilizar las funcionalidades implementadas. 
Este menú aceptará órdenes línea a línea, de una forma muy parecida al comportamiento del intérprete de Python.
Sin embargo, nuestro menú sólo contará con las siguientes opciones, donde las partes entre ángulos son los argumentos:
convertir euros bitcoins <cantidad>
convertir bitcoins euros <cantidad>
contar <texto>
palindromo <texto>
temperaturas <varios números separados por comas> <umbral>
cifrar <texto> <desplazamiento> (sólo si se implementa el apartado 6)
descifrar <texto> <desplazamiento> (sólo si se implementa el apartado 6)
productos
productos nuevo <nombre>
productos borrar <índice>
salir
'''
 
def menu():
     while True:
            introducido: str = input('->')
            lista_introducido = introducido.split()
            
            #menu de conversion
            if lista_introducido[0] == 'convertir':
               if lista_introducido[1] == 'euros':
                    print(euros_a_bitcoins(lista_introducido[3]))
               elif lista_introducido[1] == 'bitcoins':
                    print(bitcoins_a_euros(lista_introducido[3]))
                    
            #menu de contar vocales
            elif lista_introducido[0] == 'contar':
                suma: int = 0
                for i in lista_introducido[1:]:
                      elemento = str(i.lower())
                      vocales_contadas = contar_vocales(elemento)
                      suma += vocales_contadas
                print(suma)
                
            #menu de palindromos
            elif lista_introducido[0] == 'palindromo':
                lista: list = []
                for i in lista_introducido[1:]:
                     elemento = i.lower()
                     lista.append(elemento)
                union: str = (" ".join(lista))
                print(es_palindromo(union))
                
            #menu de temperaturas
            elif lista_introducido[0] == 'temperaturas':
                temps: list[str] = lista_introducido[1].split(',')
                temps_float: list[float] = [float(elemento) for elemento in temps]
                umbral: float = float(lista_introducido[-1])
                print(max_temperaturas(temps_float, umbral))
                
            elif lista_introducido[0] == 'salir':
                print("¡Adiós!")
                break

			#menu de productos
            elif lista_introducido[0] == 'productos':
                if len(lista_introducido) > 1:
                    if lista_introducido[1] == 'nuevo':
                        prod = lista_introducido[2:]
                        prod2 = str(" ".join(prod))
                        insertar(prod2)
                        mostrar_productos()
                    elif lista_introducido[1] == 'borrar':
                        numero = int(lista_introducido[2])
                        borrar(numero)
                        #mostrar_productos()
                elif len(lista_introducido) == 1:
                    mostrar_productos()
                        
            else:
                 print("Comando no reconocido")
            

                     
                        
if __name__ == '__main__':
    menu()