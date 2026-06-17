# Promedios por alumno 
def promedios():
    lista_promedios = []
    
    for alumno in alumnos:
        
        prom = (alumno[1] + alumno[2]) / 2
        lista_promedios.append([alumno[0],prom])
        
    return lista_promedios

# Función que busca los promedios más repetidos
def moda():
    lista_promedios = promedios()
    solo_promedios = []
    for i in lista_promedios:
        solo_promedios.append(i[1])
        
    lista_moda = []

    # Recorrer lista de promedios
    for promedio in solo_promedios:
        encontrado = False   # Lo declaramos como NO encontrado antes de buscarlo
        for fila in lista_moda: # Lo buscamos
            if fila[0] == promedio:   
                fila[1] += 1 # aumentar contador del promedio
                encontrado = True # Lo encontramos

        # Si no lo encuentra lo suma a la lista e inicia un contador
        if encontrado == False:
            lista_moda.append([promedio,1])

    maximo = 0
    prommax = []
    for cantidad in lista_moda:
        if cantidad[1] > maximo:
            maximo = cantidad[1]
            prommax = [cantidad[0]]
        elif cantidad[1] == maximo:
            prommax.append(cantidad[0])

    moda = prommax
    return moda

alumnos = []

while len(alumnos) < 3:
    alumno = input("Nombre del alumno: ").capitalize()
    nota1 = int(input("Primer nota: "))
    nota2 = int(input("Segunda nota: "))
    alumnos.append([alumno,nota1,nota2])

for alumno in alumnos:
    print("Nombre: ",alumno[0])
    print("Nota 1: ",alumno[1])
    print(f"Nota 2: {alumno[2]}\n")

while True:
    print("1. Ver promedios // 2. Ver moda")
    opcion = int(input("Elija: "))

    if opcion == 1:
        lista_promedios = promedios()
        print(lista_promedios)
    elif opcion == 2:
        modas = moda()
        print(modas)
    else:
        print("Adios")
        salir = input("Presione enter para salir.")
        break
    

            
