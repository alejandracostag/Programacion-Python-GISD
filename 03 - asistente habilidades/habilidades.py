import shlex
from listadelacompra_clases import ListaCompra

class Habilidad:
    '''Abstracción del concepto de habilidad en un asistente.'''

    def __init__(self, nombre, descripcion=None):
        self.nombre = nombre
		# Si no nos dan descripción, usamos la documentación
        self.descripcion = descripcion or self.__doc__
		# La línea anterior es equivalente a escribir:
		# if descripcion:
		#   self.descripcion = descripcion
		# else:
		#   self.descripcion = self.__doc__

    def invocar(self):
        """Invocar la habilidad. No acepta parámetros"""
        print(f'Se ha invocado la habilidad {self.nombre}')
        
    def ayuda(self):
        """Devolver la descripción de la habilidad"""
        texto = self.descripcion or self.invocar.__doc__
        print(texto)


class Divisas(Habilidad):
    '''Conversión de divisas'''
    def __init__(self, *args, tasa=0.85, **kwargs):
        # La clase padre (Habilidad) se encarga de inicializar los atributos
        super().__init__(*args, **kwargs)
		# Una vez han sido inicializados los atributos, añadimos los específicos de esta clase (Divisas)
        self.tasa = tasa

    def invocar(self, cantidad):
        '''Convertir una cantidad la divisa original a la divisa objetivo'''
        return round(float(cantidad) * self.tasa, 2)

class Menu:
    '''Menú interactivo de gestión de habilidades.'''

    def __init__(self, habilidades:list[Habilidad]):
        # habilidades es una LISTA
        # self.habilidades es un diccionario de nombre -> habilidad
        self.habilidades: dict[str, Habilidad]  = {}
        for hab in habilidades:
            self.habilidades[hab.nombre] = hab

    def ayuda(self, habilidad=None):
        '''
        Muestra ayuda del uso del menú. Si no se especifica una habilidad,
        se muestra la ayuda general. Esta ayuda general muestra la lista
        de habilidades, una por línea, y la descripción de cada habilidad.

        Si se especifica una habilidad, se muestra su ayuda específica.
        '''
        if not habilidad:
            print('Habilidades disponibles:')
            for hab in self.habilidades.values():
                print(f'\t{hab.nombre}:\t{hab.descripcion}')
        elif habilidad not in self.habilidades:
            print(f'Habilidad no encontrada: {habilidad}')
        else:
            self.habilidades[habilidad].ayuda()

    def lanzar(self):
        '''Recibe instrucciones del usuario en bucle.'''
        while True:
            linea = input('> ')
            if self.ejecutar(linea):
                break

    def convertir_linea(self, linea):
        '''Convierte una línea del usuario en comando + argumentos'''
        #tokens: list[str] = shlex.split(linea)
        #comando: str = tokens[0]
        #args: list[str] = tokens [1:]
        #string_args: str = "".join(args)
        comando, *args = shlex.split(linea)
        return comando, args
    
    def ejecutar(self, linea):
        '''
        Recibe una línea del usuario y ejecuta la acción requerida
        Devuelve True cuando se desea parar la ejecución.
        '''
        try:
            comando, args = self.convertir_linea(linea)
            
            if comando == "salir":
                return True
            elif comando == "ayuda":
                if len(args) == 0:
                    self.ayuda()
                else:
                    self.ayuda(args[0])
                    
            elif comando in self.habilidades:
                habilidad = self.habilidades[comando]
                
                if isinstance(habilidad, HabilidadSubcomandos):
                    if not args:
                        print("Faltan argumentos para el subcomando.")
                    else:
                        subcomando = args[0]
                        sub_args = args[1:]
                        habilidad.invocar(subcomando, *sub_args)
                else:
                    resultado = habilidad.invocar(*args)
                    if resultado is not None:
                        print(resultado)
                        
            else:
                print(f"Comando no reconocido: {comando}")
                self.ayuda()
                
        except TypeError:
            print("Número incorrecto de argumentos")
        except ValueError:
            print("Tipo de dato incorrecto")

    def emular(self, linea):
        '''Ejecuta una línea, mostrando por pantalla el comando'''
        print('>', linea)
        self.ejecutar(linea)

# apartado de Menus alternativos - 9
class MenuComas(Menu):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
    # Comando y argumentos separados por comas
    def convertir_linea(self, linea: str):
        #comando, *args = linea.split(",")
        #return comando, args
        tokens: list[str] = linea.split(",")
        comando: str = tokens[0]
        args: list[str] = [arg.strip() for arg in tokens[1:] if arg.strip()]
        #string_args: str = " ".join(args)
        return comando, args

class MenuPrompt(Menu):
    #El símbolo al inicio de cada línea es configurable
    def __init__(self, habilidades, prompt="> "):
        super().__init__(habilidades)
        self.prompt = prompt
        
    def emular(self, linea):
        """Ejecuta una línea, mostrando por pantalla el comando"""
        print(self.prompt, linea)
        self.ejecutar(linea)
        
    def lanzar(self):
        '''Sobrescribe lanzar para usar un prompt personalizado.'''
        while True:
            linea = input(self.prompt)
            if self.ejecutar(linea):
                break
            
class MenuPreguntas(Menu):
    def convertir_linea(self):
        comando: str = input("Introduce el comando: ").strip()
        if comando == "salir":
            return comando, ""  # No necesita argumentos.

        if comando not in self.habilidades and comando != "ayuda":
            print(f"Comando no válido: {comando}")
            return None, None  # Señal de comando inválido.

        argumentos = []
        while True:
            argumento: str = input("Introduce un argumento (deja vacío para terminar): ").strip()
            if not argumento:
                break
            argumentos.append(argumento)

        string_args = " ".join(argumentos)
        return comando, string_args
            
    
    def ejecutar(self):
        '''
        Recibe una línea del usuario y ejecuta la acción requerida

        Devuelve True cuando se desea parar la ejecución.
        '''
        comando, string_args = self.convertir_linea() #recibe dos strings
        
        if not comando:
            return False
            
        if comando == "salir":
            print("Saliendo del menú...")
            return True
    
        elif comando == "ayuda":
            if string_args:
                self.ayuda(string_args)  
            else:
                self.ayuda()
            return False

        elif comando in self.habilidades:
            habilidad = self.habilidades[comando]
            if string_args and string_args.strip().lower() == "ayuda":
                print(f"=== Ayuda de {comando} ===")
                habilidad.ayuda()
                return False
            if isinstance(habilidad, HabilidadSubcomandos):
                if string_args:
                    args_list = string_args.split()
                    if args_list:
                        subcomando = args_list[0]
                        sub_args = args_list[1:] if len(args_list) > 1 else []
                    habilidad.invocar(subcomando, *sub_args)
                else: 
                    print("Faltan argumentos para el subcomando") 
                    habilidad.ayuda() 
            else:
                #Para habilidades normales (no subcomandos)
                if string_args:
                    resultado = habilidad.invocar(*string_args.split())
                    if resultado is not None:
                        print(resultado)
                else:
                    print("Faltan argumentos")
                    habilidad.ayuda()
            return False
        else:
            print(f"Habilidad no encontrada: {comando}")
            self.ayuda()
            return False 
    
    def lanzar(self):
        """
        Ciclo principal del menú. Solicita al usuario comandos y ejecuta
        habilidades hasta que se introduce el comando 'salir'.
        """
        while True:  
            if self.ejecutar():
                print("¡Hasta luego!")
                break
    
    def ayuda(self, habilidad=None):
        if not habilidad:
            print('Habilidades disponibles:')
            for hab in self.habilidades.values():
                print(f'\t{hab.nombre}:\t{hab.descripcion}')
            return
            
        if habilidad not in self.habilidades:
            print(f'Habilidad no encontrada: {habilidad}')
            return

        self.habilidades[habilidad].ayuda()  # Muestra la documentación específica.
    
class ListaDeLaCompra(ListaCompra):
    """Gestión muy simple de lista de la compra"""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.productos = []

    def invocar(self, *args):
        #El comando es lista, ya que está definido en la prueba como el nombre
        comando: str = args[0]
        args: tuple = args[1:] 
        args: list = list(args)
        i= 0

        for i in range (0, len(args)-1):
            if args[i].startswith('(') and args[i+1].endswith(')'):
                etiquetas: str = args[i] + ' ' + args[i+1]
                del args[i+1]
                args[i]= etiquetas
        
        if comando == "insertar":
            self.insertar(*args)
        elif comando == "mostrar":
            if len(args) > 0:
                print(args)
                self.mostrar(*args)
            else:
                self.mostrar()
        elif comando == "borrar":
            self.borrar(*args)
        elif comando == "cantidad":
            print(len(self.productos))
        else:
            print("Comando no reconocido.")
            
    def insertar(self, nombre: str, precio: float = 0, categoria: str = "Sin categoría", etiquetas: str =(), prioridad: int =3):
        print(nombre)
        lista_etiquetas: list[str] = []
        # Si las etiquetas son una cadena
        if isinstance(etiquetas, str):
            etiquetas = etiquetas.strip("()").split(",")

            # Dividimos las etiquetas por comas y eliminamos espacios extra
            for etiqueta in etiquetas:
                etiqueta_limpia: str = etiqueta.strip()
                if etiqueta_limpia: #si ya no tiene espacios en blanco
                    lista_etiquetas.append(etiqueta_limpia)
        
        else:
            # Si ya es una tupla, la convertimos a lista
            lista_etiquetas = list(etiquetas)

        # Convertimos la lista a tupla
        tupla_etiquetas = tuple(lista_etiquetas)

        producto: dict[str, any] = {"nombre": nombre, 
                                "precio": float(precio), 
                                "categoria": categoria, 
                                "etiquetas": tupla_etiquetas, 
                                "prioridad": int(prioridad),
                                "comprado": False}
        self.productos.append(producto)
            
    def borrar(self, indice: int):
        índice = int(indice)
        if 0 <= índice < len(self.productos):
            del self.productos[índice]
        else: 
            print("índice fuera de rango")
            
    def mostrar(self, comprados:bool = False, etiquetas: list[str] = [], categorias: list[str] = []):
            if len(self.productos) == 0:
                print("No hay productos")
            else: 
                for producto in self.productos:
                    # Si NO queremos comprados → ocultar los comprados
                    if not comprados and producto["comprado"]: #si comprados ha sido marcado como False, todos los productos que hayan sido comprados no aparecen en el mensaje
                        continue
                    
                    if etiquetas:
                        if not any(etiqueta in producto["etiquetas"] for etiqueta in etiquetas): #se comprueba si al menos una etiqueta esta presente en el objeto
                            continue
                        
                    if categorias and producto["categoria"] not in categorias:
                        continue


                    datos = ""
                    if producto["comprado"] == True:
                        datos += "[x]"
                    else:
                        datos += "[ ]"
                    asteriscos = "*"*producto["prioridad"]
                    etiquetaSalida = ""
                    for etiqueta in producto["etiquetas"]:
                        etiquetaSalida += "#" + etiqueta +" "
                    guion = " - "
                    datos += " " + producto["categoria"] + guion + producto["nombre"] + guion + asteriscos + guion + str(producto["precio"]) + "€" + guion + etiquetaSalida
                    print(datos)
					
    
            
    def cantidad(self) -> int:
        cantidad: int = len(self.productos) 
        print(cantidad)
        return cantidad
     
    def ordenar(self):
        '''
        Se ordena la lista de productos, poniendo aquellos con mayor prioridad al principio.
        Los productos ya comprados se colocal al final.
        '''
        for i in range(1, len(self.productos)):
            producto_actual: dict = self.productos[i]
            j = i - 1
            while j >= 0 and (self.productos[j]["prioridad"]< producto_actual["prioridad"]) or (self.productos[j]["prioridad"] == producto_actual["prioridad"] and not self.productos[j]["prioridad"] and producto_actual["prioridad"]):
                self.productos[j + 1] = self.productos[j]
                j -= 1
                self.productos[j + 1] = producto_actual

        listamover: list[int] = []
        for i in range(len(self.productos)):
            if self.productos[i]["comprado"]:
                listamover.append(i)
        for i in listamover:
            produ = self.productos.pop(i)
            self.productos.append(produ)

    def ayuda(self):
        print("Acepta las acciones: insertar, borrar, mostrar y cantidad")



# # Descomentar para desarrollar el apartado de Subcomandos
class HabilidadSubcomandos(Habilidad):
     '''Un tipo de habilidad que permite invocar varios sub-comandos'''
     def subcomandos(self):
        '''
        Devuelve un diccionario de subcomandos a funciones.
        
         p.e.:
             {
             'insertar': self.insertar_producto,
             'borrar': self.borrar_producto,
             }
         '''
        return {}

     def invocar(self, subcomando, *args):
        if subcomando not in self.subcomandos():
            self.ayuda()
        else:
            metodo = self.subcomandos()[subcomando]
            metodo(*args)

     def ayuda(self):
         print('Comando:\t', self.nombre)
         print('Descripción:\t', self.descripcion)
         print('Subcomandos:')
         # Muestra información de cada uno de los subcomandos
         for sub, func in self.subcomandos().items():
            print(f'\t{sub}: {func.__doc__ }')


#8. Refactorización de códigos
class Contador(Habilidad):
    #Refactorización de vocales
    """Contador de vocales"""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def invocar(self, texto: str):
        """Contar el número de vocales en el texto."""
        contador: int = 0
        for letra in texto.lower():
            if letra in ['a','e','i','o','u','á','é','í','ó','ú']:
                contador += 1
        print(contador)

class DetectorPalindromos(Habilidad): 
    #Refactorización de Palíndromos
    """Detector de palíndromos."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def invocar(self, texto: str):
        """Detecta si el texto introducido es palíndromo."""
        minuscula: str = texto.lower()
        sin_espacios: str = minuscula.replace(" ","")
        inversa: str = sin_espacios[::-1]
        if inversa == sin_espacios:
            print('Es palindromo')
            return True
        else:
            print('No es palindromo')
            return False
        
class ListaCompraP2(HabilidadSubcomandos):
    #Refactorización de Lista de la compra
    """Lista de la compra avanzada."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.productos = []
        
    def subcomandos(self):
        return {
        'insertar': self.insertar,
        'borrar': self.borrar,
        'mostrar': self.mostrar,
        'cantidad': self.ordenar,
        'comprado': self.cambiar_estado,
        'ordenar': self.ordenar
        }
    
    def cambiar_estado(self, indice):
        """Cambia el estado de comprado / no comprado del producto con el indice dado."""
        indice = int(indice)
        if 0 <= indice < len(self.productos):
            self.productos[indice]["comprado"] = not self.productos[indice]["comprado"]
        else:
            print("No existe producto para el índice seleccionado")
            

## PRUEBAS

def prueba_menu_simple():
    habilidades = [
        Divisas('bitcoin2euro', tasa=49929.38, descripcion='Conversión de bitcoins a euros'),
        Divisas('euro2bitcoin', tasa=1/49929.38, descripcion='Conversión de euros a bitcoins'),
    ]
    m = Menu(habilidades)
    m.emular('ayuda')
    m.emular('bitcoin2euro 1')
    m.emular('euro2bitcoin 1000')
    m.emular('ayuda noexiste')
    m.emular('ayuda bitcoin2euro')
    
def prueba_menu_subcomandos():
    habilidades = [
        Divisas('bitcoin2euro', tasa=49929.38),
        Divisas('euro2bitcoin', tasa=1/49929.38),
        ListaDeLaCompra('listadelacompra', 'Gestión de la lista de la compra')
    ]
    m = Menu(habilidades)
    m.emular('ayuda')
    m.emular('ayuda listadelacompra')
    m.emular('listadelacompra insertar "plátanos canarios" 5.25 Alimentación "frutas, postre"')
    m.emular('listadelacompra insertar Pimientos 1.50 Alimentación')
    m.emular('listadelacompra listar')
    m.emular('listadelacompra borrar 0')
    m.emular('listadelacompra listar')
    
    
def menu_comas():
    habilidades = [
        Divisas('bitcoin2euro', tasa=49929.38),
        Divisas('euro2bitcoin', tasa=1/49929.38),
        ListaCompraP2('listadelacompra', 'Gestión de la lista de la compra')
        ]
    m = MenuComas(habilidades)
    m.lanzar()
    
def menu_preguntas():
    habilidades = [
        Divisas('bitcoin2euro', tasa=49929.38),
        Divisas('euro2bitcoin', tasa=1/49929.38),
        ListaCompraP2('listadelacompra', 'Gestión de la lista de la compra')
        ]
    m = MenuPreguntas(habilidades)
    m.lanzar()
    
def menu_prompt():
    habilidades = [
        Divisas('bitcoin2euro', tasa=49929.38),
        Divisas('euro2bitcoin', tasa=1/49929.38),
        ListaCompraP2('listadelacompra', 'Gestión de la lista de la compra')
        ]
    prompt = input("Introduce el prompt que quieres usar (por ejemplo '>> ' o '# '): ")
    m = MenuPrompt(habilidades, prompt)
    m.lanzar()

def menu_normal():
    habilidades = [
        Divisas('bitcoin2euro', tasa=49929.38, descripcion='Conversión de bitcoins a euros'),
        Divisas('euro2bitcoin', tasa=1/49929.38, descripcion='Conversión de euros a bitcoins'),
        ListaCompraP2('listadelacompra', 'Gestión de la lista de la compra')
    ]
    m = Menu(habilidades)
    m.lanzar()
    

if __name__ == '__main__':
    #prueba_menu_simple()
    #prueba_menu_subcomandos()
    #menu_comas()
    #menu_preguntas()
    menu_normal()
    #menu_prompt()


