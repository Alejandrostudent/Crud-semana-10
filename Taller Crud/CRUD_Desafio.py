productos = []

def generar_ID():
    print("__ Generar ID __")
    if len(productos) == 0:
        return 1 #Alejandro Maldonado
    else:
        return productos [-1][0] + 1

def crear_productos():
    try:
        print("__ Generar productos __")
        nombre = input("Ingrese el nombre: ")
        precio = float(input("Ingrese el precio: ")) #Alejandro Maldonado
        stock = int (input("Ingrese el stock: "))
        producto = [generar_ID(), nombre, precio, stock]
        productos.append(producto)
        print("Creacion de producto exitosa.")
    except:
        print("Error: Debe ingresar numeros para precio y stock.")

def listar_Productos():
    print (" __ Listar Productos __")
    print ("|  Id  |  Nombre  |  Precio  |  Stock  |") # Alejandro Maldonado
    if len(productos) == 0:
        print ("No existen productos registrados") #Alejandro Maldonado
    else:
        for producto in productos:
            print(f"|  {producto [0]}   |   {producto [1]}   |    {producto [2]:.2f}   |      {producto [3]}  |")

def Actualizar_producto():
    try:
        print("__ Actualizar Producto __")
        id_buscar = int(input("Ingrese el id del producto que desea actualizar: ")) 
        id_encontrado = False
        
        for x in range(len(productos)):
            if productos[x][0] == id_buscar:
                nuevo_nombre = input("Ingrese el nombre: ")
                nuevo_precio = float(input("Ingrese el precio: ")) #Alejandro Maldonado
                nuevo_stock = int(input("Ingrese el stock: "))
                
                productos[x][1] = nuevo_nombre
                productos[x][2] = nuevo_precio #Alejandro Maldonado
                productos[x][3] = nuevo_stock 
                id_encontrado = True
                print("Actualizacion exitosa")
                break
        
        if not id_encontrado:
            print("El producto no existe")
    except:
        print("Error: Entrada inválida.")

def eliminar_producto():
    try:
        id_buscar = int(input("Ingrese el id del producto que desea eliminar: "))
        encontrado = False
        
        for producto in productos:
            if producto[0] == id_buscar: #Alejandro Maldonado
                productos.remove(producto)
                print("Producto eliminado")
                encontrado = True
                break 
        if not encontrado:
            print("Producto no encontrado.")
    except:
        print("Error: El ID debe ser un número entero.")
def menu ():
    while True: 
        print(" << Menu de productos >> ")
        print("1. Crear producto")
        print("2. Listar producto")
        print("3. Actualizar producto") #Alejandro Maldonado
        print("4. Eliminar producto")
        print("5. Salir")
        try: 
            opcion= int(input("Ingrese la opcion que desea: "))

            match (opcion):

                case 1:
                    print("<< Crear producto >>")
                    crear_productos() #Alejandro Maldonado
                case 2:
                    print("<< Listar producto >>")
                    listar_Productos()
                case 3:
                    print("<< Actualizar producto >>") #Alejandro Maldonado
                    Actualizar_producto()
                case 4:
                    print("<< Eliminar producto >>")
                    eliminar_producto()
                case 5: 
                    print("<< Salir >>") #Alejandro Maldonado
                    break
                case _:
                    print ("Opcion invalida. Vuelva a intentarlo") # Alejandro Maldonado
        except:
            print("Error ingrese un numero valido.")
menu ()