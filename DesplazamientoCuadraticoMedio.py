import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

RW = open(f"PromediosRW.txt","r")
RWSA = open(f"PromediosRWSA.txt","r")


promRW = RW.readlines()
listRW = "".join(promRW).replace("[ ","").replace("]","").replace("   "," ").replace("  "," ").replace("\n","").split(" ")

promRWSA = RWSA.readlines()
listRWSA = "".join(promRWSA).replace("[ ","").replace("]","").replace("   "," ").replace("  "," ").replace("\n","").split(" ")

xRW = []
for i in range(len(listRW)):
    xRW.append(i)

xRWSA = []
for i in range(len(listRWSA)):
    xRWSA.append(i)

fig,axs = plt.subplots(2, 1, layout='constrained')
axs[0].plot(xRW,listRW)
axs[0].set_title(f"Desplazamiento cuadratico medio Random Walk")
axs[0].set_xlabel("Numero de pasos")
axs[0].set_ylabel("Desplazamiento cuadratico medio")

axs[1].plot(xRWSA,listRWSA)
axs[1].set_title(f"Desplazamiento cuadratico medio Self Avoiding Random Walk")
axs[1].set_xlabel("Numero de pasos")
axs[1].set_ylabel("Desplazamiento cuadratico medio")

axs[0].yaxis.set_major_locator(MaxNLocator(nbins=8))
axs[1].yaxis.set_major_locator(MaxNLocator(nbins=8))

plt.tight_layout()
plt.show()
plt.show()

