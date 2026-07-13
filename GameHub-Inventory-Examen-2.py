#URL DEL REPOSITORIO GITHUB: https://github.com/KillerExtream264Funcamento7/GameHub-Inventory-Examen-

def stock_plataforma(plataforma, juegos, inventario):
    total_stock = 0
    plataforma_buscada = plataforma.strip().lower()
    
    for codigo, datos in juegos.items():
        if datos[1].lower() == plataforma_buscada:
            if codigo in inventario:
                total_stock = total_stock + inventario[codigo][1]
                
    print(f"El total de stock disponibles es: {total_stock}")


def busqueda_precio(precio_minimo, precio_maximo, juegos, inventario):
    resultados = []
    for codigo, datos_inv in inventario.items():
        precio = datos_inv[0]
        stock = datos_inv[1]
        
        if precio >= precio_minimo and precio <= precio_maximo:
            if stock > 0:
                if codigo in juegos:
                    titulo = juegos[codigo][0]
                    texto_resultado = f"{titulo}--{codigo}"
                    resultados.append(texto_resultado)
                
    if len(resultados) > 0:
        resultados.sort()
        print(f"Los juegos encontrados son: {resultados}")
    else:
        print("No hay juegos en ese rango de precios")


def buscar_codigo(codigo, juegos):
    codigo_mayuscula = codigo.strip().upper()
    if codigo_mayuscula in juegos:
        return codigo_mayuscula
    else:
        return None


def actualizar_precios(codigo, nuevo_precio, juegos, inventario):
    codigo_encontrado = buscar_codigo(codigo, juegos)

    if codigo_encontrado != None:
        inventario[codigo_encontrado][0] = nuevo_precio
        return True
    else:
        return False   
    

def eliminar_juego(codigo, juegos, inventario): 
    codigo_encontrado = buscar_codigo(codigo, juegos)

    if codigo_encontrado != None:
        del juegos[codigo_encontrado]
        del inventario[codigo_encontrado]
        return True 
    else:
        return False 
    
def validar_codigo(codigo, juegos):
   codigo_limpio = codigo.strip()
   if codigo_limpio == "":
        return False
   else:
        if codigo_limpio.upper() in juegos:
            return False
        else:
            return True
        
def validar_titulo(titulo):
    if titulo.strip() == "": 
        return False 
    else:
        return True  

def validar_plataforma(plataforma):
    if plataforma.strip() == "":
        return False
    else:
        return True
    

def validar_genero(genero):
    if genero.strip() == "":
        return False
    else:
        return True

def validar_clasificacion(clasificacion):
    clasificacion_limpia = clasificacion.strip().upper()
    if clasificacion_limpia == 'E' or clasificacion_limpia == 'T' or clasificacion_limpia == 'M':
        return True
    else:
        return False

def validar_multiplayer(multiplayer):
    multiplayer_limpio = multiplayer.strip().lower()
    if multiplayer_limpio == 's' or multiplayer_limpio == 'n':
        return True
    else:
        return False

def validar_editor(editor):
    if editor.strip() == "":
        return False
    else:
        return True
    
def validar_precio(precio_texto):
    try:
        valor = int(precio_texto)
        if valor > 0:
            return True
        else:
            return False
    except ValueError:
        return False

def validar_stock(stock_texto):
    try:
        valor = int(stock_texto)
        if valor >= 0:
            return True
        else:
            return False
    except ValueError:
        return False


def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock, juegos, inventario):
    codigo_mayuscula = codigo.strip().upper()
    
    if codigo_mayuscula in juegos:
        return False
    else:
        es_multijugador_verdadero = False
        if multiplayer.strip().lower() == 's':
            es_multijugador_verdadero = True
        else:
            es_multijugador_verdadero = False
        
        juegos[codigo_mayuscula] = [
            titulo.strip(), 
            plataforma.strip(), 
            genero.strip(), 
            clasificacion.strip().upper(), 
            es_multijugador_verdadero, 
            editor.strip()
        ]
        inventario[codigo_mayuscula] = [int(precio), int(stock)]
        return True


def mostrar_menu():
    print(" MENÚ PRINCIPAL ")
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")


def leer_opcion():
    opcion_ingresada = input("Ingrese opción: ")
    return opcion_ingresada


def main():
    
    juegos = {
        'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
        'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
        'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
        'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
        'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
        'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate'],
    }

    inventario = {
        'G001': [9990, 7],
        'G002': [19990, 0],
        'G003': [42990, 3],
        'G004': [14990, 5],
        'G005': [17990, 9],
        'G006': [39990, 2],
    }
   
    
    while True:
        mostrar_menu()
        opcion = leer_opcion()
    
        if opcion == '1':
            plataforma_ingresada = input ("ingrese la plataforma a consultar:")
            stock_plataforma(plataforma_ingresada, juegos, inventario)

        elif opcion == '2':
            while True:
                try:
                    precio_minimo = int(input("ingrese el precio minimo: ")) 
                    precio_maximo = int(input("ingrese el precio maximo: ")) 

                    if precio_minimo < 0 or precio_maximo < 0:
                        print("Los precios deben ser mayores o iguales a cero. porfavor intente nuevamente.")
                        continue 

                    if precio_minimo >= precio_maximo:
                        print("El precio minimo debe ser menor al precio maximo porfavor intente nuevamente.")
                        continue 

                    break 
                except ValueError:
                    print("Debe ingresar valores enteros")
            
            busqueda_precio(precio_minimo, precio_maximo, juegos, inventario)
            
        elif opcion == '3':
            while True:
                codigo_ingresado = input("Ingrese código del juego: ")
                nuevo_precio_texto = input("Ingrese nuevo precio: ")
                
                if validar_precio(nuevo_precio_texto) == False:
                    print("Debe ingresar un valor entero mayor a cero.")
                else:
                    nuevo_precio_numero = int(nuevo_precio_texto)
                    exito = actualizar_precios(codigo_ingresado, nuevo_precio_numero, juegos, inventario)
                    
                    if exito == True:
                        print("Precio actualizado")
                    else:
                        print("El código no existe")
                
                respuesta = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                if respuesta == 'n':
                    break
                    
        elif opcion == '4':
            codigo_nuevo = input("Ingrese código del juego: ")
            if validar_codigo(codigo_nuevo, juegos) == False:
                print("Error: Código vacío o ya existente.")
                continue
                
            titulo_nuevo = input("Ingrese titulo: ")
            if validar_titulo(titulo_nuevo) == False:
                print("Error: El título no puede estar vacío.")
                continue
                
            plataforma_nueva = input("Ingrese plataforma: ")
            if validar_plataforma(plataforma_nueva) == False:
                print("Error: La plataforma no puede estar vacía.")
                continue
                
            genero_nuevo = input("Ingrese género: ")
            if validar_genero(genero_nuevo) == False:
                print("Error: El género no puede estar vacío.")
                continue
                
            clasificacion_nueva = input("Ingrese clasificación (E, T, M): ")
            if validar_clasificacion(clasificacion_nueva) == False:
                print("Error: Clasificación inválida (debe ser E, T o M).")
                continue
                
            multiplayer_nuevo = input("¿Es multiplayer? (s/n): ")
            if validar_multiplayer(multiplayer_nuevo) == False:
                print("Error: Respuesta inválida para multiplayer (s/n).")
                continue
                
            editor_nuevo = input("Ingrese editor: ")
            if validar_editor(editor_nuevo) == False:
                print("Error: El editor no puede estar vacío.")
                continue
                
            precio_nuevo = input("Ingrese precio: ")
            if validar_precio(precio_nuevo) == False:
                print("Error: El precio debe ser un número entero mayor a cero.")
                continue
                
            stock_nuevo = input("Ingrese stock: ")
            if validar_stock(stock_nuevo) == False:
                print("Error: El stock debe ser un número entero mayor o igual a cero.")
                continue
            
            pudo_agregar = agregar_juego(codigo_nuevo, titulo_nuevo, plataforma_nueva, genero_nuevo, clasificacion_nueva, multiplayer_nuevo, editor_nuevo, precio_nuevo, stock_nuevo, juegos, inventario)
            
            if pudo_agregar == True:
                print("Juego agregado")
            else:
                print("El código ya existe")
                
        elif opcion == '5':
            codigo_eliminar = input("Ingrese código del juego a eliminar: ")
            pudo_eliminar = eliminar_juego(codigo_eliminar, juegos, inventario)
            
            if pudo_eliminar == True:
                print("Juego eliminado")
            else:
                print("El código no existe")
                
        elif opcion == '6':
            print("Programa finalizado.")
            break
        else:
            print("Debe seleccionar una opción válida")

if __name__ == '__main__':
    main()