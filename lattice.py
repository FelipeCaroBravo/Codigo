import math
r = 50
N = []
def vecinos ():
    N = []
    lat = open("lattice.xyz", "r")
    latL = lat.readlines()
    lat.close()
    for lin in latL[2:]:
        ind = lin.strip().split()
        x, y, z = float(ind[1]), float(ind[2]), float(ind[3])
        N.append([x, y, z])

    for i in range(len(N)):
        for j in range(i + 1, len(N)):
            d = math.sqrt((N[i][0] - N[j][0])**2 + (N[i][1] - N[j][1])**2 + (N[i][2] - N[j][2])**2)
            if (d <= r):
                print(f"El punto {i} es vecino de {j}")

vecinos()