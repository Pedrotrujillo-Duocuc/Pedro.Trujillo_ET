def mostrar_menu():
    print('====== MENU PRINCIPAL ======')
    print('1. Unidades por categoria')
    print('2. Busqueda de herramientas por rango de precio')
    print('3. Actualizar precio de herramienta')
    print('4. Agregar herramienta')
    print('5. eliminar herramienta')
    print('6. Salir')

def leer_opcion(opc):
    while True:
        try:
            opc = int(input('Ingrese su opcion (1-6): '))
            if opc <= 0 or opc > 6:
                print('Ingrese una opcion valida')
            else:
                return opc 
                break
        except ValueError:
            print('Ingrese una opcion valida')

def buscar_codigo(herramientas,codigo):
    if herramientas[codigo] == str:
        codigo = True
    else:
        codigo = False

def unidades_categoria(herramientas,bodega,categoria,codigo):
    for codigo in herramientas:
        if categoria == bodega[codigo][1]:
            categoria = bodega[codigo][1] + bodega[codigo][1]
        return categoria

def busqueda_precio(p_min,p_max):
    pass

def actualizacion_precio(bodega, codigo, nuevo_precio):
    buscar_codigo(herramientas,codigo)
    if buscar_codigo == True:
        bodega[codigo][1].pop
        bodega[codigo][nuevo_precio].append
        return True

def validar_codigo(codigo):
    if codigo == ' ':
        print('No espacios vacios ni en blanco')
    else:
        return True
def validar_nombre(nombre):
    if nombre == ' ':
        print('No espacios vacios ni en blanco')
    else: 
        return True
def validar_categoria(categoria):
    if categoria == ' ':
        print('No espacios vacios ni en blanco')
    else:
        return True

def validar_subcategoria(subcategoria):
    if subcategoria == ' ':
        print('No espacios vacios ni en blanco')
    else:
        return True
    
def validar_marca(marca):
    if marca == ' ':
        print('No espacios vacios ni en blanco')
    else:
        return True
    
def validar_pais_origen(pais_origen):
    if pais_origen == ' ':
        print('No espacios vacios ni en blanco')
    else:
        return True
    
def validar_es_electrica(es_electrica):
    if es_electrica == True:
        return True
    elif es_electrica == False:
        return False

def validar_precio(precio):
    try:
        if precio <= 0:
            print('ingrese una cantidad mayor a 0')
        else:
            return True
    except ValueError:
        print('ingrese una numero valido mayor a 0')

def validar_unidades(unidades):
    try:
        if unidades <= 0:
            print('ingrese una cantidad mayor a 0')
        else:
            return True
    except ValueError:
        print('ingrese una numero valido mayor a 0')

def agregar_herramienta(herrramientas,bodega,codigo,nombre,categoria,subcategoria,marca,pais_origen,es_electrica,precio,unidades):
    if validar_codigo == True:
        herramientas[codigo][-1].append()
    else:
        print('')
    if validar_nombre == True:
        herramientas[codigo][0].append()
    else:
        print('')
    if validar_categoria == True:
        herramientas[codigo][1].append()
    else:
        print('')
    if validar_subcategoria == True:
        herramientas[codigo][2]
    else:
        print('')
    if validar_marca == True:
        herramientas[codigo][3]
    else:
        print('')
    if validar_pais_origen == True:
        herramientas[codigo][4]
    else:
        print('')
    if validar_es_electrica == True or False:
        herramientas[codigo][5]
    if validar_precio == True:
        bodega[codigo][0]
    else:
        print('')
    if validar_unidades == True:
        bodega[codigo][1].append



herramientas = {'H001' : ['Taladro Percutor', 'electrica', 'taladro', 'bosh', 'Alemania', True],
                'H002' : ['Martillo Carpintero', 'manual', 'martillo', 'Stanley', 'USA', False],
                'H003' : ['Sierra Circular', 'electrica', 'sierra', 'DeWalt', 'USA', True],
                'H004' : ['Nivel Laser', 'medicion', 'nivel', 'Leica', 'Suiza', True],
                'H005' : ['juego Llaves', 'manual', 'llave', 'Tramontina', 'Brasil', False],
                'H006' : ['Lijadora Orbital', 'electrica', 'Lijadora', 'Makita', 'Japon', True]}

bodega = {
    'H001' : [89990, 8],
    'H002' : [12990, 15],
    'H003' : [149990, 3],
    'H004' : [199990, 0],
    'H005' : [34990, 6],
    'H006' : [79990, 4]}
opc = 0
opcion = 's'
codigo = list(bodega)

while opc != 6:
    mostrar_menu()
    opc = leer_opcion(opc)    
    if opc == 1:
        categoria = input('Ingrese la categoria a consultar: ').strip().lower()
        unidades_categoria(herramientas,bodega,categoria)
        print(categoria)
    elif opc == 2:
        pass
    elif opc == 3:
        while opcion == 's':
            if nuevo_precio <= 0:
                print('Ingrese un numero entero mayor a 0')
            else:
                try:
                    nuevo_precio = int(input('Ingrese el nuevo precio: '))
                except ValueError:
                    print('ingrese un numero valido')
                actualizacion_precio(bodega, codigo, nuevo_precio)
                opcion = input('¿desea actualizar otro precio (s/n): ')
                if opcion == 'n':
                    break
    elif opc == 4:
        codigo = input('ingrese codigo de la herramienta: ')
        validar_codigo(codigo)
        nombre = input('ingrese nombre: ')
        validar_nombre(nombre)
        categoria = input('ingrese categoria: ')
        validar_categoria(categoria)
        subcategoria = input('ingrese subcategoria: ')
        validar_subcategoria(subcategoria)
        marca = input('ingrese marca: ')
        validar_marca(marca)
        pais_origen = input('ingrese pais de origen: ')
        validar_pais_origen(pais_origen)
        es_electrica = input('Es electrica (s/n): ').lower().upper()
        validar_es_electrica(es_electrica)
        precio = int(input('ingrese precio: '))
        validar_precio(precio)
        unidades = int(input('ingrese unidades: '))
        validar_unidades(unidades)
        agregar_herramienta(herramientas,bodega,codigo,nombre,categoria,subcategoria,marca,pais_origen,es_electrica,precio,unidades)
print('Programa finalizado')