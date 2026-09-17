import math
import random
import numpy as np
import os
from collections import Counter

r = 50      # Radio maximo para considerar que dos puntos de la grilla son vecinos.
T = 1000     # Temperatura inicial
fT = 0.9        # Factor de disminucion de la temperatura   
k = 0.001    # Constante que pondera la energia asociada a los angulos.   
angArr = 180        # Angulo objetivo de la cadena.      
e = 10000       # Penalizacion energetica por posiciones repetidas.
eCruce = 10000     # Penalizacion por cada cruce entre segmentos

tolCruce = 0.2     # Tolerancia geometrica para considerar cruce
# Numero de puntos de la cadena si no existe archivo de topologia.
# Si existe topo.tcl, este valor se reemplaza por el numero de puntos de la topologia.
nMovimientos = 20

cantMods = 5000     # Cantidad total de modificaciones que se intentaran realizar sobre la cadena.
nCiclos = 100       # Cada cuantas modificaciones se guarda la configuracion y se disminuye la temperatura.
maxTries = 300      # Numero maximo de intentos para encontrar un movimiento aceptado antes de detener el programa.

archivoLattice = "lattice.xyz"              #Archivo de entrada con la grilla
archivoTopo = "topo.tcl"                    #Archivo de entrada con la topologia
archivoSalida = "PosicionesLattice.xyz"     #Archivo de salida para visualizar en VMD

random.seed(10)

def contRepetidos(indArr):           #Funcion que cuenta cuantas posiciones repetidas tiene el arreglo
    conteos = Counter(indArr)
    return sum(cantidad * (cantidad - 1) // 2 for cantidad in conteos.values())

def esVecino(arr, ind1, ind2):           #Funcion que revisa si dos puntos son vecinos segun la distancia r
    if(ind1 == ind2):
        return False
    dx = arr[ind1][0] - arr[ind2][0]
    dy = arr[ind1][1] - arr[ind2][1]
    dz = arr[ind1][2] - arr[ind2][2]
    return dx*dx + dy*dy + dz*dz <= r*r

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
    v1 = pA - pB
    v2 = pC - pB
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
                if(ang != None):
                    angulos.append(ang)
    return angulos

def calcular_E(arr, indArr, enlacesCadena):      #Funcion que calcula la energia total de una configuracion
    angulos = angulosCadena(arr, conexionesCadena)
    E = 0
    for ang in angulos:
        E += k*((ang - angArr)**2)
    E += e * contRepetidos(indArr)
    nCruces = contCruces(arr, indArr, enlacesCadena)
    E += eCruce * nCruces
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

def rndArr():        #Funcion que crea una cadena lineal aleatoria con puntos vecinos
    N = []
    N.append(grid[0])
    ind = 0
    indArr = [0]
    while(len(N) < nMovimientos):
        ind = random.choice(vecinosPos[ind])
        N.append(grid[ind])
        indArr.append(ind)
    print(f"{indArr} \n {len(N)}")
    return N, indArr

def distanciaSegmentos(p1, p2, q1, q2):         # Calcula la distancia minima entre dos segmentos en 3D
    u = p2 - p1
    v = q2 - q1
    w = p1 - q1
    a = np.dot(u, u)
    b = np.dot(u, v)
    c = np.dot(v, v)
    d = np.dot(u, w)
    eSeg = np.dot(v, w)
    D = a * c - b * b
    SMALL = 1e-12
    if a < SMALL or c < SMALL:
        return None
    sD = D
    tD = D
    if D < SMALL:
        sN = 0.0
        sD = 1.0
        tN = eSeg
        tD = c
    else:
        sN = b * eSeg - c * d
        tN = a * eSeg - b * d
        if sN < 0:
            sN = 0
            tN = eSeg
            tD = c
        elif sN > sD:
            sN = sD
            tN = eSeg + b
            tD = c
    if tN < 0:
        tN = 0
        if -d < 0:
            sN = 0
        elif -d > a:
            sN = sD
        else:
            sN = -d
            sD = a
    elif tN > tD:
        tN = tD
        if -d + b < 0:
            sN = 0
        elif -d + b > a:
            sN = sD
        else:
            sN = -d + b
            sD = a
    sc = 0 if abs(sN) < SMALL else sN / sD
    tc = 0 if abs(tN) < SMALL else tN / tD
    punto1 = p1 + sc * u
    punto2 = q1 + tc * v
    return np.linalg.norm(punto1 - punto2)

def contCruces(arr, indArr, enlaces):       # Cuenta los cruces entre segmentos no conectados
    cont = 0
    for i in range(len(enlaces)):
        a, b = enlaces[i]
        for j in range(i + 1, len(enlaces)):
            c, d = enlaces[j]
            if a == c or a == d or b == c or b == d:
                continue
            if (indArr[a] == indArr[c] or indArr[a] == indArr[d] or indArr[b] == indArr[c] or indArr[b] == indArr[d]):
                continue
            distancia = distanciaSegmentos(arr[a], arr[b], arr[c], arr[d])
            if distancia is not None and distancia <= tolCruce:
                cont += 1
    return cont

grid = []
lat = open(archivoLattice, "r")
latL = lat.readlines()
lat.close()
for lin in latL[2:]:
    ind = lin.strip().split()
    x, y, z = float(ind[1]), float(ind[2]), float(ind[3])
    grid.append([x, y, z])
grid = np.array(grid, dtype=float)
vecinosPos = [[] for _ in range(len(grid))]
for i in range(len(grid)):
    for j in range(i + 1, len(grid)):
        if (esVecino(grid, i, j)):
            vecinosPos[i].append(j)
            vecinosPos[j].append(i)
            #print(f"El punto {i} es vecino de {j}")

if(os.path.exists(archivoTopo)):
    conexionesCadena = leer_topologia(archivoTopo)
    nMovimientos = len(conexionesCadena)
    N = []
    indArr = []
    for i in range(nMovimientos):
        N.append(grid[0])
        indArr.append(0)
    print("Se uso archivo de topologia")
    print("La cadena inicial parte con todos los puntos en grid[0]")
else:
    N, indArr = rndArr()
    conexionesCadena = [[] for _ in range(nMovimientos)]
    for i in range(nMovimientos - 1):
        conexionesCadena[i].append(i + 1)
        conexionesCadena[i + 1].append(i)
    print("No se encontro archivo de topologia, se creo cadena lineal aleatoria")
    print(conexionesCadena)

print("La cadena inicial parte con todos los puntos en grid[0]")
open(archivoSalida, "w").close()
enlacesCadena = enlaces_cs(conexionesCadena)
EActual = calcular_E(N,indArr, enlacesCadena)
for i in range(cantMods):
    contTries = 0
    while(contTries < maxTries):
        indArrAntes = indArr.copy()
        rand = random.randint(0, 1)
        if(rand == 0):
            ind = list(range(len(N)))
            random.shuffle(ind)
            for rnd in ind:
                kjArr, kjIndArr = kink_jump(N, indArr, rnd, conexionesCadena)
                if(indArr != kjIndArr):
                    ENueva = calcular_E(kjArr, kjIndArr, enlacesCadena)
                    deltaE = ENueva - EActual
                    if(deltaE <= 0):
                        P = 1
                    else:
                        P = math.exp(-deltaE / T)
                    prob = random.random()
                    if(prob < P):
                        N = kjArr
                        indArr = kjIndArr
                        EActual = ENueva
                        break
        elif(rand == 1):
            enlaces = enlacesCadena.copy()
            random.shuffle(enlaces)
            for enlace in enlaces:
                b = enlace[0]
                c = enlace[1]
                csArr, csIndArr = crankshaft(N, indArr, b, c, conexionesCadena)
                if(indArr != csIndArr):
                    ENueva = calcular_E(csArr, csIndArr, enlacesCadena)
                    deltaE = ENueva - EActual
                    if(deltaE <= 0):
                        P = 1
                    else:
                        P = math.exp(-deltaE / T)
                    prob = random.random()
                    if(prob < P):
                        N = csArr
                        indArr = csIndArr
                        EActual = ENueva
                        break
        if(indArrAntes != indArr):
            break
        else:
            contTries += 1
    if(contTries >= maxTries):
        print("No se encontro ningun movimiento valido")
        break
    if((i + 1) % nCiclos == 0):
        T *= fT
        posiciones = open(archivoSalida, "a")
        posiciones.write(f"{len(N)}\n")
        posiciones.write(f"E = {EActual} | T = {T}\n")
        for p in N:
            posiciones.write(f"C {p[0]} {p[1]} {p[2]}\n")
        posiciones.close()
        print(f"Se guardo la modificacion {i + 1} en {archivoSalida} | E = {EActual} | T = {T}")