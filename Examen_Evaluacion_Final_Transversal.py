
def leer_opcion():
    while True:
        try:
            op = int(input("Opción: "))
            if op >= 1 and op <= 6:
                return op
            else:
                print("Debe seleccionar una opción válida")
        except:
            print("Debe seleccionar una opción válida")

def buscar_codigo(codigo, peliculas):

    for c in peliculas:
        if c == codigo:
            return True
    return False

def cupos_genero(genero, peliculas, cartelera):
    total = 0
    for codigo in peliculas:
        if peliculas[codigo][1] == genero:
            total += cartelera[codigo][1]
    print("Cupos:", total)

def buscar_precio(minimo, maximo, peliculas, cartelera):
    lista = []
    for codigo in cartelera:
        if cartelera[codigo][0] >= minimo and cartelera[codigo][0] <= maximo:
            if cartelera[codigo][1] > 0:
                lista.append(peliculas[codigo][0] + "--" + codigo)
    print(lista)

def actualizar_precio(codigo, precio, cartelera):
    if codigo in cartelera:
        cartelera[codigo][0] = precio
        return True
    return False

def agregar(codigo, datos, precio, cupos, peliculas, cartelera):
    if codigo in peliculas:
        return False
    peliculas[codigo] = datos
    cartelera[codigo] = [precio, cupos]
    return True

def eliminar(codigo, peliculas, cartelera):
    if codigo in peliculas:
        del peliculas[codigo]
        del cartelera[codigo]
        return True
    return False

peliculas = {
"P101":["Luz de Otoño","drama",110,"B","Español",False],
"P102":["Noche Neón","accion",125,"C","Ingles",True],
"P103":["Planeta Agua","documental",90,"A","Español",False]
}

cartelera = {
"P101":[5990,40],
"P102":[7990,0],
"P103":[4990,25]
}

while True:
    print("\n1.Cupos género")
    print("2.Buscar precio")
    print("3.Actualizar precio")
    print("4.Agregar película")
    print("5.Eliminar película")
    print("6.Salir")

    opcion = leer_opcion()

    if opcion == 1:
        genero = input("Género: ")
        cupos_genero(genero,peliculas,cartelera)

    elif opcion == 2:
        minimo = int(input("Precio mínimo: "))
        maximo = int(input("Precio máximo: "))
        buscar_precio(minimo,maximo,peliculas,cartelera)

    elif opcion == 3:
        codigo = input("Código: ")
        precio = int(input("Nuevo precio: "))

        if actualizar_precio(codigo,precio,cartelera):
            print("Precio actualizado")
        else:
            print("Código no existe")

    elif opcion == 4:
        codigo = input("Código: ")
        titulo = input("Título: ")
        genero = input("Género: ")
        precio = int(input("Precio: "))
        cupos = int(input("Cupos: "))

        datos = [
            titulo,
            genero,
            100,
            "A",
            "Español",
            False
        ]
        if agregar(codigo,datos,precio,cupos,peliculas,cartelera):
            print("Película agregada")
        else:
            print("Código ya existe")

    elif opcion == 5:
        codigo = input("Código: ")

        if eliminar(codigo,peliculas,cartelera):
            print("Película eliminada")
        else:
            print("Código no existe")
    else:
        print("Programa finalizado.")
        break
    