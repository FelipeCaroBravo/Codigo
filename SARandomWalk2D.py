import random
import numpy as np
import matplotlib.pyplot as plt

def rndPos(pos):        #Funcion que genera nuevos movimentos aleatorios
    vertOhor = random.randint(0, 1)    #Movimiento vertical u horizontal
    if (vertOhor == 0):
        arOab = random.randint(0, 1)   #Movimiento hacia arriba o hacia abajo
        if (arOab == 0):
            posAux = np.add(pos, (0, 1))
        elif (arOab == 1):
            posAux = np.add(pos, (0, -1))
    elif (vertOhor == 1):
        izqOder = random.randint(0, 1)   #Movimiento hacia la izquierda o hacia la derecha
        if (izqOder == 0):
            posAux = np.add(pos, (-1, 0))
        elif (izqOder == 1):
            posAux = np.add(pos, (1, 0))
    return posAux

def chkPos(arrPos, pos):        #Funcion que revisa si la posicion existe en el arreglo
    if(any(np.array_equal(arr,pos)for arr in arrPos)):
        return True
    else:
        return False

def chkArrayEqual(arrPos, arrPos1):
    if len(arrPos) != len(arrPos1):
        return False
    return all(np.array_equal(arrPos[i], arrPos1[i]) for i in range(len(arrPos)))

def chkArray(arrPos):        #Funcion que revisa si el arreglo contiene posiciones repetidas
    xPosChk = [arrPos[x][0] for x in range(len(arrPos))]
    yPosChk = [arrPos[y][1] for y in range(len(arrPos))]
    if(len(set(zip(xPosChk,yPosChk))) == len(arrPos)):
        return False
    else:
        return True
          
def end_point_rotation(arrPos, iniOfin):        #Funcion que rota el indice "eprIndex" de un arreglo "arrPos" entregando un nuevo arreglo
    arrPosEPR = [p.copy() for p in arrPos]
    rnd = random.randint(0, 1)
    if(iniOfin == 0):       #Rotacion del punto inicial
        p = [[arrPos[0][0]-arrPos[1][0], arrPos[0][1]-arrPos[1][1]]]
        if(rnd == 0):       #Rotacion 90º
            arrPosEPR[0][0] = -p[0][1] + arrPos[1][0]
            arrPosEPR[0][1] = p[0][0] + arrPos[1][1]
        elif(rnd == 1):       #Rotacion -90º
            arrPosEPR[0][0] = p[0][1] + arrPos[1][0]
            arrPosEPR[0][1] = -p[0][0] + arrPos[1][1]
    elif(iniOfin == 1):       #Rotacion del punto final
        p = [[arrPos[nMovimientos-1][0]-arrPos[nMovimientos-2][0], arrPos[nMovimientos-1][1]-arrPos[nMovimientos-2][1]]]
        if(rnd == 0):       #Rotacion 90º
            arrPosEPR[nMovimientos-1][0] = -p[0][1] + arrPos[nMovimientos-2][0]
            arrPosEPR[nMovimientos-1][1] = p[0][0] + arrPos[nMovimientos-2][1]
        elif(rnd == 1):       #Rotacion -90º
            arrPosEPR[nMovimientos-1][0] = p[0][1] + arrPos[nMovimientos-2][0]
            arrPosEPR[nMovimientos-1][1] = -p[0][0] + arrPos[nMovimientos-2][1]
    return arrPosEPR

def reptation(arrPos, iniOfin):        #Funcion que elimina la primer posicion de un arreglo y genera una nueva entregando un nuevo arreglo
    arrPosR = [p.copy() for p in arrPos]
    if(iniOfin == 0):
        arrPosR.pop(0)
        arrPosR.append(rndPos(arrPos[len(arrPos)-1]))
    elif(iniOfin == 1):
        arrPosR.pop(nMovimientos-1)
        arrPosR.insert(0, rndPos(arrPos[0]))
    return arrPosR

def kink_jump(arrPos, kjIndex):         
    arrPosKJ = [p.copy() for p in arrPos]
    if  ((arrPos[kjIndex][0] == arrPos[kjIndex-1][0]+1 and arrPos[kjIndex][1] == arrPos[kjIndex+1][1]-1) or (arrPos[kjIndex][0] == arrPos[kjIndex+1][0]+1 and arrPos[kjIndex][1] == arrPos[kjIndex-1][1]-1)):
        arrPosKJ[kjIndex][0] = arrPosKJ[kjIndex][0] - 1
        arrPosKJ[kjIndex][1] = arrPosKJ[kjIndex][1] + 1
    elif((arrPos[kjIndex][0] == arrPos[kjIndex-1][0]+1 and arrPos[kjIndex][1] == arrPos[kjIndex+1][1]+1) or (arrPos[kjIndex][0] == arrPos[kjIndex+1][0]+1 and arrPos[kjIndex][1] == arrPos[kjIndex-1][1]+1)):
        arrPosKJ[kjIndex][0] = arrPosKJ[kjIndex][0] - 1
        arrPosKJ[kjIndex][1] = arrPosKJ[kjIndex][1] - 1
    elif((arrPos[kjIndex][0] == arrPos[kjIndex+1][0]-1 and arrPos[kjIndex][1] == arrPos[kjIndex-1][1]-1) or (arrPos[kjIndex][0] == arrPos[kjIndex-1][0]-1 and arrPos[kjIndex][1] == arrPos[kjIndex-1][1]-1)):
        arrPosKJ[kjIndex][0] = arrPosKJ[kjIndex][0] + 1
        arrPosKJ[kjIndex][1] = arrPosKJ[kjIndex][1] + 1
    elif((arrPos[kjIndex][0] == arrPos[kjIndex-1][0]-1 and arrPos[kjIndex][1] == arrPos[kjIndex+1][1]+1) or (arrPos[kjIndex][0] == arrPos[kjIndex+1][0]+1 and arrPos[kjIndex][1] == arrPos[kjIndex-1][1]-1)):
        arrPosKJ[kjIndex][0] = arrPosKJ[kjIndex][0] + 1
        arrPosKJ[kjIndex][1] = arrPosKJ[kjIndex][1] - 1
    return arrPosKJ

def crankshaft(arrPos, csIndex):
    arrPosCS = [p.copy() for p in arrPos]
    puedeAdelante = csIndex + 2 < len(arrPos)
    puedeAtras = csIndex - 2 >= 0
    if(puedeAdelante and ((arrPos[csIndex][0] == arrPos[csIndex+1][0]-1 and arrPos[csIndex][1] == arrPos[csIndex-1][1]+1 and arrPos[csIndex+1][1] == arrPos[csIndex+2][1]+1) or (arrPos[csIndex][0] == arrPos[csIndex+1][0]+1 and arrPos[csIndex][1] == arrPos[csIndex-1][1]+1 and arrPos[csIndex+1][1] == arrPos[csIndex+2][1]+1))):
        arrPosCS[csIndex][1] = arrPos[csIndex][1] - 2
        arrPosCS[csIndex+1][1] = arrPos[csIndex+1][1] - 2
    elif(puedeAtras and ((arrPos[csIndex][0] == arrPos[csIndex-1][0]-1 and arrPos[csIndex][1] == arrPos[csIndex+1][1]+1 and arrPos[csIndex-1][1] == arrPos[csIndex-2][1]+1) or (arrPos[csIndex][0] == arrPos[csIndex-1][0]+1 and arrPos[csIndex][1] == arrPos[csIndex+1][1]+1 and arrPos[csIndex-1][1] == arrPos[csIndex-2][1]+1))):
        arrPosCS[csIndex][1] = arrPos[csIndex][1] - 2
        arrPosCS[csIndex-1][1] = arrPos[csIndex-1][1] - 2
    elif(puedeAdelante and ((arrPos[csIndex][0] == arrPos[csIndex+1][0]-1 and arrPos[csIndex][1] == arrPos[csIndex-1][1]-1 and arrPos[csIndex+1][1] == arrPos[csIndex+2][1]-1) or (arrPos[csIndex][0] == arrPos[csIndex+1][0]+1 and arrPos[csIndex][1] == arrPos[csIndex-1][1]-1 and arrPos[csIndex+1][1] == arrPos[csIndex+2][1]-1))):
        arrPosCS[csIndex][1] = arrPos[csIndex][1] + 2
        arrPosCS[csIndex+1][1] = arrPos[csIndex+1][1] + 2
    elif(puedeAtras and ((arrPos[csIndex][0] == arrPos[csIndex-1][0]-1 and arrPos[csIndex][1] == arrPos[csIndex+1][1]-1 and arrPos[csIndex-1][1] == arrPos[csIndex-2][1]-1) or (arrPos[csIndex][0] == arrPos[csIndex-1][0]+1 and arrPos[csIndex][1] == arrPos[csIndex+1][1]-1 and arrPos[csIndex-1][1] == arrPos[csIndex-2][1]-1))):
        arrPosCS[csIndex][1] = arrPos[csIndex][1] + 2
        arrPosCS[csIndex-1][1] = arrPos[csIndex-1][1] + 2
    elif(puedeAdelante and ((arrPos[csIndex][1] == arrPos[csIndex+1][1]+1 and arrPos[csIndex][0] == arrPos[csIndex-1][0]-1 and arrPos[csIndex+1][0] == arrPos[csIndex+2][0]-1) or (arrPos[csIndex][1] == arrPos[csIndex+1][1]-1 and arrPos[csIndex][0] == arrPos[csIndex-1][0]-1 and arrPos[csIndex+1][0] == arrPos[csIndex+2][0]-1))):
        arrPosCS[csIndex][0] = arrPos[csIndex][0] + 2
        arrPosCS[csIndex+1][0] = arrPos[csIndex+1][0] + 2
    elif(puedeAtras and ((arrPos[csIndex][1] == arrPos[csIndex-1][1]+1 and arrPos[csIndex][0] == arrPos[csIndex+1][0]-1 and arrPos[csIndex-1][0] == arrPos[csIndex-2][0]-1) or (arrPos[csIndex][1] == arrPos[csIndex-1][1]-1 and arrPos[csIndex][0] == arrPos[csIndex+1][0]-1 and arrPos[csIndex-1][0] == arrPos[csIndex-2][0]-1))):
        arrPosCS[csIndex][0] = arrPos[csIndex][0] + 2
        arrPosCS[csIndex-1][0] = arrPos[csIndex-1][0] + 2
    elif(puedeAdelante and ((arrPos[csIndex][1] == arrPos[csIndex+1][1]+1 and arrPos[csIndex][0] == arrPos[csIndex-1][0]+1 and arrPos[csIndex+1][0] == arrPos[csIndex+2][0]+1) or (arrPos[csIndex][1] == arrPos[csIndex+1][1]-1 and arrPos[csIndex][0] == arrPos[csIndex-1][0]+1 and arrPos[csIndex+1][0] == arrPos[csIndex+2][0]+1))):
        arrPosCS[csIndex][0] = arrPos[csIndex][0] - 2
        arrPosCS[csIndex+1][0] = arrPos[csIndex+1][0] - 2
    elif(puedeAtras and ((arrPos[csIndex][1] == arrPos[csIndex-1][1]+1 and arrPos[csIndex][0] == arrPos[csIndex+1][0]+1 and arrPos[csIndex-1][0] == arrPos[csIndex-2][0]+1) or (arrPos[csIndex][1] == arrPos[csIndex-1][1]-1 and arrPos[csIndex][0] == arrPos[csIndex+1][0]+1 and arrPos[csIndex-1][0] == arrPos[csIndex-2][0]+1))):
        arrPosCS[csIndex][0] = arrPos[csIndex][0] - 2
        arrPosCS[csIndex-1][0] = arrPos[csIndex-1][0] - 2
    return arrPosCS
    
#random.seed(10)
nPruebas = 1   #Numero de Pruebas
nMovimientos = 10  #Numero de movimientos por prueba
maxTries = 100  #Maximo numero de intentos para no revisitar una coordenada

desc = 0    #Cantidad de pruebas descartadas

prom = open(f"PromediosRWSA.txt","a")
prom.truncate(0)

W = [[]for _ in range(nMovimientos)]    #Funcion W(N)

i = 0
while(i < nPruebas):
    pos = np.array([0,0])    #Posicion inicial
    posAux = np.array([0,0])    #Posicion inicial auxiliar
    N = []      #Posicion actual
    M = []      #Numero de movimiento
    xPos = []   #Posicion x
    yPos = []   #Posicion y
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
            W[j].append(((pos[0]-0)**2)+((pos[1]-0)**2))
            j+=1    

    if (contTries<maxTries):
        i+=1
    else:
        desc+=1

P = 0.9
cantMods = 5000
posiciones = open(f"Posiciones.xyz", "w")
posiciones.truncate(0)
posiciones.close()
for i in range(cantMods):
    contTries = 0

    while(contTries < maxTries):
        prob = random.random()
        NAntes = [p.copy() for p in N]
        rand = random.randint(1, 4)
        if(rand == 1):
            ind = list(range(1, len(N) - 1))
            random.shuffle(ind)
            for rnd in ind:
                arrPosKJ = kink_jump(N, rnd)
                if(prob < P):
                    if(chkArrayEqual(N, arrPosKJ) == False):
                        N = arrPosKJ
                        break
                elif(prob >= P):
                        if(chkArray(arrPosKJ) == False and chkArrayEqual(N, arrPosKJ) == False):
                            N = arrPosKJ
                            break
            
        elif(rand == 2):
            opc = [0, 1]
            random.shuffle(opc)
            for rnd in opc:
                arrPosR = reptation(N, rnd)
                if(prob < P):
                    if(chkArrayEqual(N, arrPosR) == False):
                        N = arrPosR
                        break
                elif(prob >= P):
                        if(chkArray(arrPosR) == False and chkArrayEqual(N, arrPosR) == False):
                            N = arrPosR
                            break
        elif(rand == 3):
            opc = [0, 1]
            random.shuffle(opc)
            for rnd in opc:
                arrPosEPR = end_point_rotation(N, rnd)
                if(prob < P):
                    if(chkArrayEqual(N, arrPosEPR) == False):
                        N = arrPosEPR
                        break
                elif(prob >= P):
                        if(chkArray(arrPosEPR) == False and chkArrayEqual(N, arrPosEPR) == False):
                            N = arrPosEPR
                            break
        elif(rand == 4):
            ind = list(range(1, len(N) - 2))
            random.shuffle(ind)
            for rnd in ind:
                arrPosCS = crankshaft(N, rnd)
                if(prob < P):
                    if(chkArrayEqual(N, arrPosCS) == False):
                        N = arrPosCS
                        break
                elif(prob >= P):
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

    if((i + 1) % 100 == 0 and P >= 0.05):
        P -= 0.05

    if((i + 1) % 100 == 0):
        posiciones = open(f"Posiciones.xyz", "a")
        posiciones.write(f"{len(N)}\n")
        posiciones.write("0\n")
        for p in N:
            posiciones.write(f"C {p[0]} {p[1]} 0\n")
        posiciones.close()
        print(f"Se guardo la modificacion {i + 1} en Posiciones.xyz")