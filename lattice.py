import math
import random
import numpy as np
import os

r = 50      # Radio maximo para considerar que dos puntos de la grilla son vecinos.
T = 1000     # Temperatura inicial   
k = 0.001    # Constante que pondera la energia asociada a los angulos.   
angArr = 180        # Angulo objetivo de la cadena.      
e = 10000       # Penalizacion energetica por posiciones repetidas.

# Numero de puntos de la cadena si no existe archivo de topologia.
# Si existe topo.tcl, este valor se reemplaza por el numero de puntos de la topologia.
nMovimientos = 20

cantMods = 5000     # Cantidad total de modificaciones que se intentaran realizar sobre la cadena.
nCiclos = 100       # Cada cuantas modificaciones se guarda la configuracion y se disminuye la temperatura.
maxTries = 200      # Numero maximo de intentos para encontrar un movimiento aceptado antes de detener el programa.
random.seed(10)

def chkArrayEqual(arrPos, arrPos1):         #Funcion que revisa si dos arreglos de posiciones son iguales
    if len(arrPos) != len(arrPos1):
        return False
    return all(np.array_equal(arrPos[i], arrPos1[i]) for i in range(len(arrPos)))

def chkArray(arrPos):        #Funcion que revisa si el arreglo contiene posiciones repetidas
    return any(np.array_equal(arrPos[i], arrPos[j]) for i in range(len(arrPos)) for j in range(i + 1, len(arrPos)))

def chkTopologia(indArr, conexionesCadena):         #Funcion que revisa si la cadena respeta las conexiones de la topologia
    for i in range(len(conexionesCadena)):
        for j in conexionesCadena[i]:
            if(i < j):
                if(esVecino(grid, indArr[i], indArr[j]) == False):
                    return False
    return True

def contRepetidos(arrPos):           #Funcion que cuenta cuantas posiciones repetidas tiene el arreglo
    cont = 0
    for i in range(len(arrPos)):
        for j in range(i + 1, len(arrPos)):
            if(np.array_equal(arrPos[i], arrPos[j])):
                cont += 1
    return cont

def esVecino(arr, ind1, ind2):           #Funcion que revisa si dos puntos son vecinos segun la distancia r
    if(ind1 == ind2):
        return False
    d = math.sqrt((arr[ind1][0] - arr[ind2][0])**2 + (arr[ind1][1] - arr[ind2][1])**2 + (arr[ind1][2] - arr[ind2][2])**2)
    if (d <= r):
        return True
    else:
        return False

def kink_jump(arr, indArr, b, conexionesCadena):        #Funcion que intenta mover un punto manteniendo sus conexiones
    kjArr = arr.copy()
    kjIndArr = indArr.copy()
    VeB = vecinosPos[indArr[b]].copy()
    random.shuffle(VeB)
    for i in (VeB):
        flag = True
        for vecinoCadena in conexionesCadena[b]:
            if(esVecino(grid, i, indArr[vecinoCadena]) == False):
                flag = False
                break
        if(flag == True):
            kjIndArr[b] = i
            kjArr[b] = grid[i]
            break
    return kjArr, kjIndArr

def crankshaft(arr, indArr, b, c, conexionesCadena):        #Funcion que intenta mover dos puntos conectados manteniendo la topologia
    csArr = arr.copy()
    csIndArr = indArr.copy()
    if(c not in conexionesCadena[b]):
        return csArr, csIndArr
    VeB = vecinosPos[indArr[b]].copy()
    random.shuffle(VeB)
    VeC = vecinosPos[indArr[c]].copy()
    random.shuffle(VeC)
    flag = False
    for i in VeB:
        flagB = True
        for vecinoB in conexionesCadena[b]:
            if(vecinoB != c):
                if(esVecino(grid, i, indArr[vecinoB]) == False):
                    flagB = False
                    break
        if(flagB == True):
            for j in VeC:
                flagC = True
                if(esVecino(grid, i, j) == False):
                    flagC = False
                if(flagC == True):
                    for vecinoC in conexionesCadena[c]:
                        if(vecinoC != b):
                            if(esVecino(grid, j, indArr[vecinoC]) == False):
                                flagC = False
                                break
                if(flagC == True):
                    csIndArr[b] = i
                    csIndArr[c] = j
                    csArr[b] = grid[i]
                    csArr[c] = grid[j]
                    flag = True
                    break
        if(flag == True):
            break
    return csArr, csIndArr

def enlaces_cs(conexionesCadena):       #Funcion que crea una lista de enlaces para aplicar crankshaft
    enlaces = []
    for i in range(len(conexionesCadena)):
        for j in conexionesCadena[i]:
            if(i < j):
                enlaces.append([i, j])
    return enlaces

def angulo3P(pA, pB, pC):       #Funcion que calcula el angulo formado por tres puntos
    v1 = np.array(pA) - np.array(pB)
    v2 = np.array(pC) - np.array(pB)
    norma1 = np.linalg.norm(v1)
    norma2 = np.linalg.norm(v2)
    if(norma1 == 0 or norma2 == 0):
        return None
    cosAng = np.dot(v1, v2) / (norma1 * norma2)
    cosAng = max(-1, min(1, cosAng))
    angulo = math.degrees(math.acos(cosAng))
    return angulo

def angulosCadena(arr, conexionesCadena):       #Funcion que calcula los angulos de la cadena segun su topologia
    angulos = []
    for i in range(len(conexionesCadena)):
        vecinos = conexionesCadena[i]
        for j in range(len(vecinos)):
            for k in range(j + 1, len(vecinos)):
                pA = arr[vecinos[j]]
                pB = arr[i]
                pC = arr[vecinos[k]]
                ang = angulo3P(pA, pB, pC)
                angulos.append(ang)
    return angulos

def calcular_E(arr, conexionesCadena):      #Funcion que calcula la energia total de una configuracion
    angCad = np.array(angulosCadena(arr, conexionesCadena))
    E = np.sum(k*((angCad-angArr)**2))
    if (chkArray(arr)):
        E+=e * contRepetidos(arr)
    return E

def leer_topologia(nombreArchivo):      #Funcion que lee un archivo topo.tcl y guarda las conexiones de la cadena
    enlaces = []
    archivo = open(nombreArchivo, "r")
    lineas = archivo.readlines()
    archivo.close()
    for lin in lineas:
        lin = lin.strip()
        if(lin == "" or lin[0] == "#"):
            continue
        datos = lin.split()
        if(len(datos) >= 4 and datos[0] == "topo" and datos[1] == "addbond"):
            a = int(datos[2])
            b = int(datos[3])
            enlaces.append([a, b])
    nPuntos = 0
    for enlace in enlaces:
        if(enlace[0] > nPuntos):
            nPuntos = enlace[0]
        if(enlace[1] > nPuntos):
            nPuntos = enlace[1]
    nPuntos += 1
    conexionesCadena = [[] for _ in range(nPuntos)]
    for enlace in enlaces:
        a = enlace[0]
        b = enlace[1]
        conexionesCadena[a].append(b)
        conexionesCadena[b].append(a)
    return conexionesCadena

def crear_conexiones_lineales(n):       #Funcion que crea las conexiones de una cadena lineal
    conexionesCadena = [[] for _ in range(n)]
    for i in range(n - 1):
        conexionesCadena[i].append(i + 1)
        conexionesCadena[i + 1].append(i)
    return conexionesCadena

def crear_cadena_desde_topologia(conexionesCadena):     #Funcion que crea una cadena inicial respetando la topologia
    intentos = 0
    while(intentos < 1000):
        N = [None for _ in range(len(conexionesCadena))]
        indArr = [-1 for _ in range(len(conexionesCadena))]
        usados = []
        indInicio = random.randint(0, len(grid) - 1)
        N[0] = grid[indInicio]
        indArr[0] = indInicio
        usados.append(indInicio)
        cola = [0]
        flag = True
        while(len(cola) > 0 and flag == True):
            actual = cola.pop(0)
            vecinosTopo = conexionesCadena[actual].copy()
            random.shuffle(vecinosTopo)
            for vecinoCadena in vecinosTopo:
                if(indArr[vecinoCadena] == -1):
                    vecinosGrid = vecinosPos[indArr[actual]].copy()
                    random.shuffle(vecinosGrid)
                    encontrado = False
                    for v in vecinosGrid:
                        if(v not in usados):
                            indArr[vecinoCadena] = v
                            N[vecinoCadena] = grid[v]
                            usados.append(v)
                            cola.append(vecinoCadena)
                            encontrado = True
                            break
                    if(encontrado == False):
                        flag = False
                        break
        if(flag == True and -1 not in indArr):
            if(chkTopologia(indArr, conexionesCadena)):
                return N, indArr
        intentos += 1
    print("No se pudo crear una cadena inicial conectada con esa topologia")
    return N, indArr
grid = []
lat = open("lattice.xyz", "r")
latL = lat.readlines()
lat.close()
for lin in latL[2:]:
    ind = lin.strip().split()
    x, y, z = float(ind[1]), float(ind[2]), float(ind[3])
    grid.append([x, y, z])
vecinosPos = [[] for _ in range(len(grid))]
for i in range(len(grid)):
    for j in range(i + 1, len(grid)):
        if (esVecino(grid, i, j)):
            vecinosPos[i].append(j)
            vecinosPos[j].append(i)
            #print(f"El punto {i} es vecino de {j}")

archivoTopo = "topo.tcl"
if(os.path.exists(archivoTopo)):
    conexionesCadena = leer_topologia(archivoTopo)
    nMovimientos = len(conexionesCadena)
    N, indArr = crear_cadena_desde_topologia(conexionesCadena)
    print("Se uso archivo de topologia")
    print(conexionesCadena)
    print(indArr)
    if(chkTopologia(indArr, conexionesCadena)):
        print("La cadena inicial respeta la topologia")
    else:
        print("La cadena inicial NO respeta la topologia")
        exit()
else:
    N = []
    N.append(grid[0])
    indArr = [0]
    ind = 0
    while(len(N) < nMovimientos):
        ind = random.choice(vecinosPos[ind])
        N.append(grid[ind])
        indArr.append(ind)
    conexionesCadena = crear_conexiones_lineales(len(N))
    print("No se encontro archivo de topologia, se creo cadena lineal")
    print(conexionesCadena)
    print(indArr)

posiciones = open(f"PosicionesLattice.xyz", "w")
posiciones.truncate(0)
posiciones.close()
for i in range(cantMods):
    contTries = 0

    while(contTries < maxTries):
        NAntes = [p.copy() for p in N]
        rand = random.randint(0, 1)
        if(rand == 0):
            ind = list(range(len(N)))
            random.shuffle(ind)
            for rnd in ind:
                kjArr, kjIndArr = kink_jump(N, indArr, rnd, conexionesCadena)
                deltaE = calcular_E(kjArr, conexionesCadena) - calcular_E(N, conexionesCadena)
                if(deltaE <= 0):
                    P = 1
                else:
                    P = math.exp(-deltaE / T)
                prob = random.random()
                if(prob < P):
                    if(chkArrayEqual(N, kjArr) == False):
                        N = kjArr
                        indArr = kjIndArr
                        break
        elif(rand == 1):
            enlaces = enlaces_cs(conexionesCadena)
            random.shuffle(enlaces)
            for enlace in enlaces:
                b = enlace[0]
                c = enlace[1]
                csArr, csIndArr = crankshaft(N, indArr, b, c, conexionesCadena)
                deltaE = calcular_E(csArr, conexionesCadena) - calcular_E(N, conexionesCadena)
                if(deltaE <= 0):
                    P = 1
                else:
                    P = math.exp(-deltaE / T)
                prob = random.random()
                if(prob < P):
                    if(chkArrayEqual(N, csArr) == False):
                        N = csArr
                        indArr = csIndArr
                        break
        if(chkArrayEqual(NAntes, N) == False):
            break 
        else:
            contTries += 1
    if(contTries >= maxTries):
        print("No se encontro ningun movimiento valido")
        break

    if((i + 1) % nCiclos == 0):
        T *= 0.9
        posiciones = open(f"PosicionesLattice.xyz", "a")
        posiciones.write(f"{len(N)}\n")
        posiciones.write("0\n")
        for p in N:
            posiciones.write(f"C {p[0]} {p[1]} {p[2]}\n")
        posiciones.close()
        print(f"Se guardo la modificacion {i + 1} en PosicionesLattice.xyz")