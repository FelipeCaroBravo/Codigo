import random
import numpy as np

def rndPos(pos):        #Funcion que genera nuevos movimentos aleatorios
    xyz = random.randint(0, 2)    #Movimiento en eje x, y o z
    if (xyz == 0):
        arOab = random.randint(0, 1)   #Movimiento hacia arriba o hacia abajo
        if (arOab == 0):
            posAux = np.add(pos, (0, 1, 0))
        elif (arOab == 1):
            posAux = np.add(pos, (0, -1, 0))
    elif (xyz == 1):
        izqOder = random.randint(0, 1)   #Movimiento hacia la izquierda o hacia la derecha
        if (izqOder == 0):
            posAux = np.add(pos, (-1, 0, 0))
        elif (izqOder == 1):
            posAux = np.add(pos, (1, 0, 0))
    elif (xyz == 2):
        atrOade = random.randint(0, 1)  #Movimiento hacia la atras o hacia adelante
        if (atrOade == 0):
            posAux = np.add(pos, (0, 0, 1))
        elif (atrOade == 1):
            posAux = np.add(pos, (0, 0, -1))
    return posAux

def chkPos(arrPos, pos):        #Funcion que revisa si la posicion existe en el arreglo
    return any(np.array_equal(arr,pos)for arr in arrPos)

def chkArrayEqual(arrPos, arrPos1):         #Funcion que revisa si un arreglo es igual a otro arreglo
    if len(arrPos) != len(arrPos1):
        return False
    return all(np.array_equal(arrPos[i], arrPos1[i]) for i in range(len(arrPos)))

def chkArray(arrPos):        #Funcion que revisa si el arreglo contiene posiciones repetidas
    return any(np.array_equal(arrPos[i], arrPos[j]) for i in range(len(arrPos)) for j in range(i + 1, len(arrPos)))
          
def end_point_rotation(arrPos, iniOfin):        #Funcion que rota el punto inicial o final en 3D entregando un nuevo arreglo
    arrPosEPR = [p.copy() for p in arrPos]
    direcciones = [np.array([1, 0, 0]), np.array([-1, 0, 0]), np.array([0, 1, 0]), np.array([0, -1, 0]), np.array([0, 0, 1]), np.array([0, 0, -1])]
    posibles = []
    if(iniOfin == 0):       #Rotacion del punto inicial
        puntoFijo = arrPos[1]
        puntoMovil = arrPos[0]
        eprIndex = 0
    elif(iniOfin == 1):     #Rotacion del punto final
        puntoFijo = arrPos[len(arrPos)-2]
        puntoMovil = arrPos[len(arrPos)-1]
        eprIndex = len(arrPos)-1
    p = puntoMovil - puntoFijo
    for d in direcciones:
        if(np.dot(p, d) == 0):
            posibles.append(d)
    if(len(posibles) > 0):
        rnd = random.randint(0, len(posibles)-1)
        arrPosEPR[eprIndex] = puntoFijo + posibles[rnd]
    return arrPosEPR

def reptation(arrPos, iniOfin):        #Funcion que elimina la primer posicion de un arreglo y genera una nueva entregando un nuevo arreglo
    arrPosR = [p.copy() for p in arrPos]
    if(iniOfin == 0):
        arrPosR.pop(0)
        arrPosR.append(rndPos(arrPos[len(arrPos)-1]))
    elif(iniOfin == 1):
        arrPosR.pop(len(arrPos)-1)
        arrPosR.insert(0, rndPos(arrPos[0]))
    return arrPosR

def kink_jump(arrPos, kjIndex):
    arrPosKJ = [p.copy() for p in arrPos]
    posAnt = arrPos[kjIndex-1]
    posAct = arrPos[kjIndex]
    posSig = arrPos[kjIndex+1]
    p1 = posAnt - posAct
    p2 = posSig - posAct
    if(np.sum(np.abs(p1)) == 1 and np.sum(np.abs(p2)) == 1 and np.dot(p1, p2) == 0):
        arrPosKJ[kjIndex] = posAnt + posSig - posAct
    else:
        print(f"La posicion {kjIndex} no cumple con los requisitos")
    return arrPosKJ

def crankshaft(arrPos, csIndex):
    arrPosCS = [p.copy() for p in arrPos]
    direcciones = [np.array([1, 0, 0]), np.array([-1, 0, 0]), np.array([0, 1, 0]), np.array([0, -1, 0]), np.array([0, 0, 1]), np.array([0, 0, -1])]
    opc = [0, 1]
    random.shuffle(opc)
    for opcion in opc:
        if(opcion == 0):
            posibles = []
            puedeAtras = csIndex - 2 >= 0
            puedeAdelante = csIndex + 1 < len(arrPos)
            if(puedeAtras and puedeAdelante):
                posAntAnt = arrPos[csIndex-2]
                posAnt = arrPos[csIndex-1]
                posAct = arrPos[csIndex]
                posSig = arrPos[csIndex+1]
                eje = posSig - posAntAnt
                p1 = posAnt - posAntAnt
                p2 = posAct - posSig
                if(np.sum(np.abs(posAnt - posAntAnt)) == 1 and np.sum(np.abs(posAct - posAnt)) == 1 and np.sum(np.abs(posSig - posAct)) == 1 and np.sum(np.abs(eje)) == 1 and np.array_equal(p1, p2) and np.dot(eje, p1) == 0):
                    for d in direcciones:
                        if(np.dot(eje, d) == 0 and np.array_equal(d, p1) == False):
                            posibles.append(d)
                    if(len(posibles) > 0):
                        rnd = random.randint(0, len(posibles)-1)
                        arrPosCS[csIndex-1] = posAntAnt + posibles[rnd]
                        arrPosCS[csIndex] = posSig + posibles[rnd]
                        return arrPosCS
        elif(opcion == 1):
            posibles = []
            puedeAtras = csIndex - 1 >= 0
            puedeAdelante = csIndex + 2 < len(arrPos)
            if(puedeAtras and puedeAdelante):
                posAnt = arrPos[csIndex-1]
                posAct = arrPos[csIndex]
                posSig = arrPos[csIndex+1]
                posSigSig = arrPos[csIndex+2]
                eje = posSigSig - posAnt
                p1 = posAct - posAnt
                p2 = posSig - posSigSig
                if(np.sum(np.abs(posAct - posAnt)) == 1 and np.sum(np.abs(posSig - posAct)) == 1 and np.sum(np.abs(posSigSig - posSig)) == 1 and np.sum(np.abs(eje)) == 1 and np.array_equal(p1, p2) and np.dot(eje, p1) == 0):
                    for d in direcciones:
                        if(np.dot(eje, d) == 0 and np.array_equal(d, p1) == False):
                            posibles.append(d)
                    if(len(posibles) > 0):
                        rnd = random.randint(0, len(posibles)-1)
                        arrPosCS[csIndex] = posAnt + posibles[rnd]
                        arrPosCS[csIndex+1] = posSigSig + posibles[rnd]
                        return arrPosCS
    print(f"El punto {csIndex} no cumple con los requisitos")
    return arrPosCS
    
random.seed(10)
nPruebas = 1   #Numero de Pruebas
nMovimientos = 10  #Numero de movimientos por prueba
maxTries = 100  #Maximo numero de intentos para no revisitar una coordenada

desc = 0    #Cantidad de pruebas descartadas

prom = open(f"PromediosRWSA.txt","a")
prom.truncate(0)

W = [[]for _ in range(nMovimientos)]    #Funcion W(N)

i = 0
while(i < nPruebas):
    pos = np.array([0,0,0])    #Posicion inicial
    posAux = np.array([0,0,0])    #Posicion inicial auxiliar
    N = []      #Posicion actual
    M = []      #Numero de movimiento
    contTries = 0    #Contador de repetidos

    j = 0
    while(j < nMovimientos):
        posAux = rndPos(pos)
        if(chkPos(N, posAux)):
            contTries+=1
            if(contTries >= maxTries):
                for k in range(j):
                    if W[k]:
                        W[k].pop()
                break
        else:
            contTries = 0
            pos = posAux
            N.insert(j,pos)
            M.insert(j,j)
            W[j].append(((pos[0]-0)**2)+((pos[1]-0)**2)+((pos[2]-0)**2))
            j+=1    

    if (contTries<maxTries):
        i+=1
    else:
        desc+=1

datos=np.array(W)
p=np.mean(datos,axis=(1))
prom.write(f"{p}")

cantMods = 5000
posiciones = open(f"Posiciones.xyz", "w")
posiciones.truncate(0)
posiciones.close()

for i in range(cantMods):
    contTries = 0

    while(contTries < maxTries):
        NAntes = [p.copy() for p in N]
        rand = random.randint(1, 4)
        if(rand == 1):
            ind = list(range(1, len(N) - 1))
            random.shuffle(ind)
            for rnd in ind:
                arrPosKJ = kink_jump(N, rnd)
                if(chkArray(arrPosKJ) == False and chkArrayEqual(N, arrPosKJ) == False):
                    N = arrPosKJ
                    break
        elif(rand == 2):
            opc = [0, 1]
            random.shuffle(opc)
            for rnd in opc:
                arrPosR = reptation(N, rnd)
                if(chkArray(arrPosR) == False and chkArrayEqual(N, arrPosR) == False):
                    N = arrPosR
                    break
        elif(rand == 3):
            opc = [0, 1]
            random.shuffle(opc)
            for rnd in opc:
                arrPosEPR = end_point_rotation(N, rnd)
                if(chkArray(arrPosEPR) == False and chkArrayEqual(N, arrPosEPR) == False):
                    N = arrPosEPR
                    break
        elif(rand == 4):
            ind = list(range(1, len(N) - 1))
            random.shuffle(ind)
            for rnd in ind:
                arrPosCS = crankshaft(N, rnd)
                if(chkArray(arrPosCS) == False and chkArrayEqual(N, arrPosCS) == False):
                    N = arrPosCS
                    break
        if(chkArrayEqual(NAntes, N) == False):
            break
        else:
            contTries += 1
    if(contTries >= maxTries):
        print("No se encontro ningun movimiento valido")
        break

    if((i + 1) % 100 == 0):
        posiciones = open(f"Posiciones3D.xyz", "a")
        posiciones.write(f"{len(N)}\n")
        posiciones.write("0\n")
        for p in N:
            posiciones.write(f"C {p[0]} {p[1]} {p[2]}\n")
        posiciones.close()
        print(f"Se guardo la modificacion {i + 1} en Posiciones3D.xyz")