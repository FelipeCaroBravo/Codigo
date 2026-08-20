import math
import random
import numpy as np

r = 50
nMovimientos = 20
P = 0.9
cantMods = 5000
maxTries = 200
random.seed(10)

def chkPos(arrPos, pos):        #Funcion que revisa si la posicion existe en el arreglo
    return any(np.array_equal(arr,pos)for arr in arrPos)

def chkArrayEqual(arrPos, arrPos1):         #Funcion que revisa si un arreglo es igual a otro arreglo
    if len(arrPos) != len(arrPos1):
        return False
    return all(np.array_equal(arrPos[i], arrPos1[i]) for i in range(len(arrPos)))

def chkArray(arrPos):        #Funcion que revisa si el arreglo contiene posiciones repetidas
    return any(np.array_equal(arrPos[i], arrPos[j]) for i in range(len(arrPos)) for j in range(i + 1, len(arrPos)))

def esVecino(arr, ind1, ind2):
    if(ind1 == ind2):
        return False
    d = math.sqrt((arr[ind1][0] - arr[ind2][0])**2 + (arr[ind1][1] - arr[ind2][1])**2 + (arr[ind1][2] - arr[ind2][2])**2)
    if (d <= r):
        return True
    else:
        return False

def kink_jump(arr, indArr, b):
    kjArr = arr.copy()
    kjIndArr = indArr.copy()
    VeB = vecinosPos[indArr[b]].copy()
    random.shuffle(VeB)
    for i in (VeB):
        if(esVecino(grid, i, indArr[b-1]) and esVecino(grid, i, indArr[b+1])):
            kjIndArr[b] = i
            kjArr[b] = grid[i]
            break
    return kjArr, kjIndArr

def crankshaft(arr, indArr, b):
    csArr = arr.copy()
    csIndArr = indArr.copy()
    VeB = vecinosPos[indArr[b]].copy()
    random.shuffle(VeB)
    VeC = vecinosPos[indArr[b+1]].copy()
    random.shuffle(VeC)
    flag = False
    for i in VeB:
        if(esVecino(grid, i, indArr[b-1])):
            for j in VeC:
                if(esVecino(grid, i, j) and esVecino(grid, j, indArr[b+2])):
                    csIndArr[b] = i
                    csIndArr[b+1] = j
                    csArr[b] = grid[i]
                    csArr[b+1] = grid[j]
                    flag = True
                    break
            if(flag == True):
                break
    return csArr, csIndArr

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

N = []
N.append(grid[0])
indArr = [0]
ind = 0
while (len(N) < nMovimientos):
    ind = random.choice(vecinosPos[ind])
    N.append(grid[ind])
    indArr.append(ind)
print(f"{indArr} \n {len(N)}")

print(f"{vecinosPos[4]}, {vecinosPos[5]}")

#kjArr, kjIndArr = kink_jump(N, indArr, 4)
#print(f"{kjIndArr} \n {len(kjArr)}")

#csArr, csIndArr = crankshaft(N, indArr, 4)
#print(f"{csIndArr} \n {len(csArr)}")

posiciones = open(f"PosicionesLattice.xyz", "w")
posiciones.truncate(0)
posiciones.close()
for i in range(cantMods):
    contTries = 0

    while(contTries < maxTries):
        prob = random.random()
        NAntes = [p.copy() for p in N]
        rand = random.randint(0, 1)
        if(rand == 0):
            ind = list(range(1, len(N) - 1))
            random.shuffle(ind)
            for rnd in ind:
                kjArr, kjIndArr = kink_jump(N, indArr, rnd)
                if(prob < P):
                    if(chkArrayEqual(N, kjArr) == False):
                        N = kjArr 
                        indArr = kjIndArr  
                        break
                elif(prob >= P):
                        if(chkArray(kjArr) == False and chkArrayEqual(N, kjArr) == False):
                            N = kjArr
                            indArr = kjIndArr
                            break
            
        elif(rand == 1):
            ind = list(range(1, len(N) - 2))
            random.shuffle(ind)
            for rnd in ind:
                csArr, csIndArr = crankshaft(N, indArr, rnd)
                if(prob < P):
                    if(chkArrayEqual(N, csArr) == False):
                        N = csArr
                        indArr = csIndArr
                        break
                elif(prob >= P):
                        if(chkArray(csArr) == False and chkArrayEqual(N, csArr) == False):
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

    if((i + 1) % 100 == 0 and P >= 0.05):
        P -= 0.05

    if((i + 1) % 100 == 0):
        posiciones = open(f"PosicionesLattice.xyz", "a")
        posiciones.write(f"{len(N)}\n")
        posiciones.write("0\n")
        for p in N:
            posiciones.write(f"C {p[0]} {p[1]} {p[2]}\n")
        posiciones.close()
        print(f"Se guardo la modificacion {i + 1} en PosicionesLattice.xyz")