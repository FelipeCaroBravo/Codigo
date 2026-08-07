import math
r = 50

def esVecino(arr, ind1, ind2):
    d = math.sqrt((arr[ind1][0] - arr[ind2][0])**2 + (arr[ind1][1] - arr[ind2][1])**2 + (arr[ind1][2] - arr[ind2][2])**2)
    if (d <= r):
        return True
    else:
        return False

def vecinos (f):
    N = []
    lat = open(f, "r")
    latL = lat.readlines()
    lat.close()
    for lin in latL[2:]:
        ind = lin.strip().split()
        x, y, z = float(ind[1]), float(ind[2]), float(ind[3])
        N.append([x, y, z])
    vecinosPos = [[] for _ in range(len(N))]
    for i in range(len(N)):
        for j in range(i + 1, len(N)):
            if (esVecino(N, i, j)):
                vecinosPos[i].append(j)
                vecinosPos[j].append(i)
                print(f"El punto {i} es vecino de {j}")

vecinos("lattice.xyz")