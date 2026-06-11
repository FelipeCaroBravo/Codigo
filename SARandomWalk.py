import random
import numpy as np
import matplotlib.pyplot as plt

def rndPos(pos):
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

def chkPos(pos1):
    if(any(np.array_equal(arr,pos1)for arr in N)):
        return True
    else:
        return False

def end_point_rotation():
    contTries = 0
    print(N[0])
    q = [[N[0][0]-N[1][0], N[0][1]-N[1][1]]]
    print(q[0])
    NAux = [0,0]
    while (contTries < maxTries):
        rnd = random.randint(0, 1)
        print(rnd)
        if(rnd == 0):
            if(chkPos(q)==False):
                NAux[0] = -q[0][1] + N[1][0]
                NAux[1] = q[0][0] + N[1][1]
                N[0] = NAux
                print(NAux)
                break
            else:
                contTries+=1
        elif(rnd == 1):
            if(chkPos(q)==False):
                NAux[0] = q[0][1] + N[1][0]
                NAux[1] = -q[0][0] + N[1][1]
                N[0] = NAux
                print(NAux)
                break
            else:
                contTries+=1
    if (contTries >= maxTries):
        print(f"No hay posiciones posibles")

def reptation(pos):
    N.pop(0)
    contTries = 0
    while (contTries < maxTries):
        posAux = rndPos(pos)
        if(chkPos(posAux)):
            contTries+=1
        else:
            contTries = 0
            pos = posAux
            N.append(pos)
            break

random.seed(10)
nPruebas = 10   #Numero de Pruebas
nMovimientos = 100  #Numero de movimientos por prueba
maxTries = 200  #Maximo numero de intentos para no revisitar una coordenada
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

    prueba = open(f"Prueba{i+1}.txt","a")
    prueba.truncate(0)

    j = 0
    while(j < nMovimientos):
        posAux = rndPos(pos)
        if(chkPos(posAux)):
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
        #reptation(pos)
        #end_point_rotation()
        xPos = [N[x][0] for x in range(len(N))]
        yPos = [N[y][1] for y in range(len(N))]
        prueba.write(f"\nPrueba {i}: \nPosicion final: {pos}\n")
        fig,ax = plt.subplots()
        ax.plot(xPos,yPos, marker = "o")
        ax.set_title(f"Prueba {i+1} X vs Y")
        ax.set_xlabel("Valores de x")
        ax.set_ylabel("Valores de y")
        print(len(set(zip(xPos,yPos)))) #Puntos distintos graficados
        i+=1
    else:
        desc+=1

datos=np.array(W)
p=np.mean(datos,axis=(1))
prom.write(f"{p}")

fig,ax = plt.subplots()
ax.plot(M,p)
ax.set_title(f"Prueba")
ax.set_xlabel("Numero de pasos")
ax.set_ylabel("Desplazamineto cuadratico")
plt.show()
print(desc)