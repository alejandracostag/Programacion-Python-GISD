'''
Módulo de gestión la lista de la compra

Un producto es un diccionario con las siguientes claves:

* nombre, prioridad, precio, etiquetas, categoria, comprado

Por ejemplo:

producto = {
  "nombre": "Huevo",
  "precio": 12.50,
  "etiquetas": ("huevos fritos", "empanada"),
  "categoria": "Alimentación",
  "comprado": False
}

En la parte 4 de está práctica veremos cómo transformar esto en una estructura más elegante.
'''

productos: list[dict] = []

def insertar(nombre:str, precio:float | int, categoria:str, etiquetas:list[str] = [], prioridad: int=3):
    '''Añade un producto nuevo a la lista con los parámetros dados'''
    producto:dict={
        "nombre" : nombre, 
        "precio" : precio, 
        "categoria" : categoria, 
        "etiquetas" : etiquetas, 
        "prioridad" : prioridad,
        "comprado" : False
        }
    productos.append(producto)


def borrar(indice: int):
    '''Borra de la lista el producto que se encuentra en la posición indicada'''
    del productos[indice]


def actualizar_precio(indice: int, precio: float):
    '''Actualiza el precio del producto con el índice dado'''
    productos[indice]["precio"] = precio


def cambiar_estado(indice: int):
    '''Cambia el estado del producto con el índice dado entre comprado o no'''
    if productos[indice]["comprado"] == False:
        productos[indice]["comprado"] = True
    else:
        productos[indice]["comprado"] = False


def mostrar_productos(comprados:bool = True, etiquetas: list[str]=[], categorias: list[str]=[]):
    '''
  Muestra por pantalla todos los productos con su información. Si un producto ya ha sido comprado, se marca con una x al comienzo.
  La prioridad se indicará mediante el uso de asteriscos (), es decir, un artículo con prioridad 5 se representará mediante cinco asteriscos (**).
  Si comprados es False, no se muestran los productos ya comprados.
  Etiquetas es una tupla o lista con etiquetas o aclaraciones. Si está vacía, se muestran
  todos los productos. Si contiene alguna etiqueta, sólo se muestran los productos
  que tengan todas las etiquetas proporcionadas.
  Categorias es una lista con las categorías que se quieren obtener. Si está vacía, se muestran
  todos los productos. Si contiene alguna categoría, solo se muestran los productos cuya categoría
  esté contenida en la lista.
  Ejemplo en que sólo un producto ha sido comprado:
  >>> mostrar_productos()
  [x] Alimentación - Arroz integral - * - 0.72 € - #risotto #arrozalacubana
  [ ] Alimentación - Huevos - * - 1.20 € - #arrozalacubana #tortilla 
  [ ] Cosméticos - Desmaquillante - *** - 4.50 € - #fiesta #teatro

  >>> mostrar_productos(etiquetas=('arrozalacubana'))
  [x] Alimentación - Arroz integral - * - 0.72 € - #risotto #arrozalacubana
  [ ] Alimentación - Huevos - * - 1.20 € - #arrozalacubana #tortilla
  '''
    for producto in productos:
        if comprados == False and producto["comprado"]:
            continue
        if etiquetas:    
            conjunto1 = set(etiquetas)
            conjunto2 = set(producto["etiquetas"])
            if not conjunto1.issubset(conjunto2):
                continue
        if len(categorias) != 0:
            if producto["categoria"] not in categorias:
                continue

        linea:str = ""
        if producto["comprado"] == True:
            linea += "[x]"
        else:
            linea += "[ ]"
        asteriscos = "*"*producto["prioridad"]
        etiq = ""
        for etiqueta in producto["etiquetas"]:
            etiq += "#" + etiqueta
        etiq = etiq.strip()
        guion = " - "
        linea += " " + producto["categoria"] + guion + producto["nombre"] + guion + asteriscos + guion + str(producto["precio"]) + "€" + guion + etiq
        print(linea)

def ordenar():
    '''
    Se ordena la lista de productos, poniendo aquellos con mayor prioridad al principio.
    Los productos ya comprados se colocal al final.
    '''
    for i in range(1, len(productos)):
        producto_actual = productos[i]
        j = i - 1
        while j >= 0 and (productos[j]['prioridad'] < producto_actual['prioridad']):
            productos[j + 1] = productos[j]
            j -= 1
            productos[j + 1] = producto_actual

    listamover: list[int] = []
    for i in range(len(productos)):
        if productos[i]["comprado"]:
            listamover.append(i)
    for i in listamover:
        produ = productos.pop(i)
        productos.append(produ)

acciones:dict = {
    "mostrar": mostrar_productos,
    "insertar": insertar,
    "borrar": borrar,
    "ordenar": ordenar,
    "precio": actualizar_precio,
    "comprado": cambiar_estado,
}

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
    #-> insertar Hierbabuena; 1.5; Alimentación; ('cocktails',);  1
    #-> mostrar
    [ ] Alimentación - Garbanzos - * - 0.68 € - #cocido #hummus
    [ ] Alimentación - Hierbabuena - * - 1.5 € - #cocktails
    #-> comprado 0
    #-> mostrar
    [x] Alimentación - Garbanzos - * - 0.68 € - #cocido #hummus
    [ ] Alimentación - Hierbabuena - * - 1.5 € - #cocktails

    '''
    while True:
        comando = input("Introduce el comando: ").split()

        match comando [0]:
            case "mostrar":
                mostrar_productos()
				
            case "insertar":
                linea_completa = " ".join(comando)
                datos = linea_completa.replace("insertar", "", 1).strip()
                partes = [p.strip() for p in datos.split(";")]
                
                nombre = partes[0]
                precio = float(partes[1])
                categoria = partes[2]
                etiquetas = [etiqueta.strip() for etiqueta in partes[3].split(",")]
                prioridad = int(partes[4])
                insertar(nombre, precio, categoria, etiquetas, prioridad)

            case "borrar":
                indice = int(comando[1])
                borrar(indice)
            
            case "actualizar precio":
                indice = int(comando[1])
                precio = float(comando[2])
                actualizar_precio(indice, precio)

            case "comprado":
                indice = int(comando[1])
                cambiar_estado(indice)

            case "ayuda":
                print("acciones disponibles: ", ",".join(acciones))

            case "salir":
                print("Adios")
                break

            case _:
                print("Comando no reconocido")
                print(menu.__doc__.strip())


def prueba_manual():
    print('Insertando 3 productos')
    insertar('Desmaquillante', 4.5, 'Cosméticos', ('fiesta', 'teatro'), 5)
    insertar('Garbanzos', 0.68, 'Alimentación', ('cocido', 'hummus'), 3)
    insertar('Hierbabuena', 1.5, 'Alimentación', ('cocktails', 'postres'), 1)

    seccion('Lista de la compra sin ordenar ni formatear')

    print(productos)

    seccion('Lista de la compra sin ordenar ni formatear (con cambio)')
    print('Cambiando un producto a comprado')
    cambiar_estado(0)
    print(productos)

    seccion('Lista de la compra sin ordenar')
    mostrar_productos()

    seccion('Lista de la compra filtradas')
    mostrar_productos(etiquetas=('cocido', ))

    seccion('Lista de la compra ordenadas')
    ordenar()
    mostrar_productos()


def seccion(texto):
    print()
    print('-' * 10, texto, '-' * 40)
    print()

def prueba_1():
    print('-- Debería estar vacía')
    mostrar_productos()
    insertar('Garganzos', 0.68, 'Alimentación', ['cocido', 'humus'], 3)
    insertar('Hierbabuena', 1.5, 'Alimentación', ['cocktails'], 1)
    print('-- Debería mostrar Garganzos y hierbabuena')
    mostrar_productos()
    cambiar_estado(1)
    print('-- Debería mostrar Garbanzos como comprados')
    mostrar_productos()
    borrar(0)
    print('-- Debería mostrar sólo Hierbabuena')
    mostrar_productos()
    
def prueba_2():
    productos.clear()
    insertar('Hierbabuena', 1.5, 'Alimentación', ['cocktails'], 1)
    insertar('Garganzos', 0.68, 'Alimentación', ['cocido', 'humus'], 3)
    print('-- Debería mostrar hierbabuena antes que garbanzos, porque se insertó antes')
    mostrar_productos()
  
    ordenar()
    #print('-- Debería mostrar Garganzos antes, porque tiene prioridad mayor')
    #mostrar_productos()
    cambiar_estado(0)
    print('-- Debería mostrar Hierbabuena antes, porque no está comprada')
    mostrar_productos()

if __name__ == "__main__":
    #prueba_manual()
    menu()
    #prueba_1()
    #prueba_2()