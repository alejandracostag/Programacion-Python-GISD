class Producto:
    def __init__(self, nombre: str, precio: float | int, categoria: str, etiquetas: tuple = (), prioridad: int = 3):
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria
        self.etiquetas = etiquetas 
        self.prioridad = prioridad
        self.comprado = False


class ListaCompra:
    def __init__(self):
        self.productos: list[Producto] = []

    def insertar(self, nombre: str, precio: float | int, categoria: str, etiquetas: tuple = (), prioridad: int = 3):
        etiquetastupla = list(etiquetas)
        for i in range(0, (len(etiquetastupla))):
            etiquetastupla[i]=etiquetastupla[i].strip("(,;)'")
            '''
            etiquetastupla[i]=etiquetastupla[i].strip(",")
            etiquetastupla[i]=etiquetastupla[i].strip(";")
            etiquetastupla[i]=etiquetastupla[i].strip(")")
            etiquetastupla[i]=etiquetastupla[i].strip("'") 
            '''
        producto = Producto(nombre, precio, categoria, tuple(etiquetastupla), prioridad)
        self.productos.append(producto)
		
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
        if 0 <= indice < len(self.productos):
            self.productos.pop(indice)

    def actualizar_precio(self, indice: int, precio: float):
        if 0 <= indice < len(self.productos):
            self.productos[indice].precio = float(precio)
            
    def cambiar_estado(self, indice: int):
        if 0 <= indice < len(self.productos):
            if self.productos[indice].comprado == False:
                self.productos[indice].comprado = True
            else:
                self.productos[indice].comprado = False
            
    def mostrar_productos(self, comprados:bool  = False, etiquetas:tuple=(), categorias: list = []):
            if len(self.productos) == 0:
                print("No hay productos")
            else: 
                for producto in self.productos:
                    #if producto.comprado and comprados == True:
                        #continue
                        
                    # Si NO queremos comprados → ocultar los comprados
                    if not comprados and producto.comprado:
                        continue
                    # Si queremos solo comprados → ocultar los NO comprados
                    if comprados and not producto.comprado:
                        continue
                    
                    elif etiquetas:    
                        conjunto1 = set(etiquetas)
                        conjunto2 = set(producto.etiquetas)
                        if not conjunto1.issubset(conjunto2):
                            continue
                    elif len(categorias) != 0:
                        if producto.categoria not in categorias:
                            continue


                    datos = ""
                    if producto.comprado == True:
                        datos += "[x]"
                    else:
                        datos += "[ ]"
                    asteriscos = "*"*producto.prioridad
                    etiquetaSalida = ""
                    for etiqueta in producto.etiquetas:
                        etiquetaSalida += "#" + etiqueta +" "
                    guion = " - "
                    datos += " " + producto.categoria + guion + producto.nombre + guion + asteriscos + guion + str(producto.precio) + "€" + guion + etiquetaSalida
                    print(datos)
                    
    def ordenar(self):
        '''
        Se ordena la lista de productos, poniendo aquellos con mayor prioridad al principio.
        Los productos ya comprados se colocal al final.
        '''
        for i in range(1, len(self.productos)):
            producto_actual = self.productos[i]
            j = i - 1
            while j >= 0 and (self.productos[j].prioridad < producto_actual.prioridad) or (self.productos[j].prioridad == producto_actual.prioridad and not self.productos[j].prioridad and producto_actual.comprado):
                self.productos[j + 1] = self.productos[j]
                j -= 1
                self.productos[j + 1] = producto_actual

        listamover: list[int] = []
        for i in range(len(self.productos)):
            if self.productos[i].comprado:
                listamover.append(i)
        for i in listamover:
            produ = self.productos.pop(i)
            self.productos.append(produ)

def menu():
    '''
    Menú interactivo para modificar la lista de la compra.
    Acciones:

    -  mostrar
    -  insertar <nombre>; <precio>; <categoria>; <etiquetas separadas por comas>; <prioridad>
    -  borrar <indice>
    -  precio <numero>; <precio>
    -  comprado <numero>
    -  ayuda
    -  salir


    Por ejemplo:

    #-> mostrar
    #-> insertar Garbanzos; 0.68; Alimentación; ('cocido', 'hummus'); 3
    #-> insertar Hierbabuena; 1.5; Alimentación; ('cocktails');  1
    #-> mostrar
    [ ] Alimentación - Garbanzos - *** - 0.68 € - #cocido #hummus
    [ ] Alimentación - Hierbabuena - * - 1.5 € - #cocktails
    #-> comprado 0
    #-> mostrar
    [x] Alimentación - Garbanzos - *** - 0.68 € - #cocido #hummus
    [ ] Alimentación - Hierbabuena - * - 1.5 € - #cocktails
    '''
    lista_compra = ListaCompra()
    comandos:dict = {
        "mostrar": lista_compra.mostrar_productos,
        "insertar": lista_compra.insertar,
        "borrar": lista_compra.borrar,
        "ordenar": lista_compra.ordenar,
        "precio": lista_compra.actualizar_precio,
        "comprado": lista_compra.cambiar_estado,
      }
    while True:
        introducir = input("Introduce el comando: ").split()

        match introducir [0]:
            case "mostrar":
                lista_compra.ordenar()
                lista_compra.mostrar_productos()

            case "insertar":
                nom = introducir[1].split(";")
                nombre = str(nom[0])
                prec = (introducir[2].split(";"))
                precio = float(prec[0])
                cate = (introducir[3].split(";"))
                categoria = (cate[0])
                etiquetas = introducir[4:-1]
                prioridad = int(introducir[-1])
                lista_compra.insertar(nombre, precio, categoria, etiquetas, prioridad)

            case "borrar":
                indice = int(introducir[1])
                lista_compra.borrar(indice)
            
            case "precio":
                ind = (introducir[1].split(";"))
                indice = int(ind[0])
                precio = float(introducir[2])
                lista_compra.actualizar_precio(indice, precio)

            case "comprado":
                indice = int(introducir[1])
                lista_compra.cambiar_estado(indice)

            case "ayuda":
                print("Acciones disponibles: ", ",".join(comandos))

            case "salir":
                print("Adios")
                break

            case _:
                print("Comando no reconocido")
                print(menu.__doc__.strip())

def prueba_manual():
    lista_compra = ListaCompra()
    print('Insertando 3 productos')
    lista_compra.insertar('Desmaquillante', 4.5, 'Cosméticos', ['fiesta', 'teatro'], 5)
    lista_compra.insertar('Garbanzos', 0.68, 'Alimentación', ['cocido', 'hummus'], 3)
    lista_compra.insertar('Hierbabuena', 1.5, 'Alimentación', ['cocktails', 'postres'], 1)

    seccion('Lista de la compra sin ordenar ni formatear')

    print(lista_compra.productos)

    seccion('Lista de la compra sin ordenar ni formatear (con cambio)')
    print('Cambiando un producto a comprado')
    lista_compra.cambiar_estado(0)
    print(lista_compra.productos)

    seccion('Lista de la compra sin ordenar')
    lista_compra.mostrar_productos()

    seccion('Lista de la compra filtradas')
    lista_compra.mostrar_productos(etiquetas=('cocido', ))

    seccion('Lista de la compra ordenadas')
    lista_compra.ordenar()
    lista_compra.mostrar_productos()


def seccion(texto):
    print()
    print('-' * 10, texto, '-' * 40)
    print()


if __name__ == "__main__":
    #prueba_manual()
	menu()