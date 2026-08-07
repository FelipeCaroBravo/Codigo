import math
import random
import numpy as np

r = 50
nMovimientos = 20
random.seed(10)

def esVecino(arr, ind1, ind2):
    d = math.sqrt((arr[ind1][0] - arr[ind2][0])**2 + (arr[ind1][1] - arr[ind2][1])**2 + (arr[ind1][2] - arr[ind2][2])**2)
    if (d <= r):
        return True
    else:
        return False

def rndArr():
    N = []
    N.append(grid[0])
    ind = 0
    test = [0]
    cont = 0
    while (len(N) < nMovimientos and cont < 100):
        indAux = random.choice(vecinosPos[ind])
        if(any(np.array_equal(arr,grid[indAux])for arr in N)):
           cont +=1
        else:
            cont = 0
            ind = indAux
            N.append(grid[ind])
            test.append(ind)
    print(f"{test} \n {len(N)}")
    return N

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

print(rndArr())