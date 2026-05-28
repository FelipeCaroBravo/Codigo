import random
import numpy as np
import matplotlib.pyplot as plt

#random.seed(10)
nPruebas = 10   #Numero de pruebas
nMovimientos = 100  #Movimientos por prueba 

prom = open(f"Promedios.txt","a")
prom.truncate(0)

W = [[]for _ in range(nMovimientos)]    #Funcion W(N)

for i in range(nPruebas):    
    pos = np.array([0,0])    #Posicion inicial
    N = []      #Posicion actual
    M = []      #Numero de movimiento
    xPos = []
    yPos = []
    prueba = open(f"Prueba{i+1}.txt","a")
    prueba.truncate(0)
    
    for j in range(nMovimientos): 
        vertOhor = random.randint(0, 1)    #Movimiento vertical u horizontal
        if (vertOhor == 0):
            arOab = random.randint(0, 1)   #Movimiento hacia arriba o hacia abajo
            if (arOab == 0):
                pos = np.add(pos, (0, 1))
                prueba.write(f"Movimiento vertical hacia arriba: {pos}\n")
            elif (arOab == 1):
                pos = np.add(pos, (0, -1))
                prueba.write(f"Movimiento vertical hacia abajo: {pos}\n")
        elif (vertOhor == 1):
            izqOder = random.randint(0, 1)   #Movimiento hacia la izquierda o hacia la derecha
            if (izqOder == 0):
                pos = np.add(pos, (-1, 0))
                prueba.write(f"Movimiento horizontal hacia la izquierda: {pos}\n")
            elif (izqOder == 1):
                pos = np.add(pos, (1, 0))
                prueba.write(f"Movimiento horizontal hacia la derecha: {pos}\n")
        
        N.insert(j, pos)
        M.insert(j, j)
        xPos.insert(j, N[j][0])
        yPos.insert(j, N[j][1])
        W[j].append(((pos[0] - 0) ** 2) + ((pos[1] - 0) ** 2))
    
    prueba.write(f"\nPrueba {i+1}: \nPosicion final: {pos}\nDesplazamiento promedio: {np.mean(W)}\n")
    
    fig,ax = plt.subplots()
    ax.plot(xPos,yPos, marker = "o")
    ax.set_title(f"Prueba {i+1} X vs Y")
    ax.set_xlabel("Valores de x")
    ax.set_ylabel("Valores de y")

datos=np.array(W)
p=np.mean(datos,axis=(1))
prom.write(f"Promedio movimiento: [x , y] \n{p}\n")

fig,ax = plt.subplots()
ax.plot(M,p)
ax.set_title(f"Dezplazamiento cuadratico en el tiempo")
ax.set_xlabel("Numero de pasos")
ax.set_ylabel("Desplazamineto cuadratico")
plt.show()