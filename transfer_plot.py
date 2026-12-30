import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt("2N7002_Transfer_Characteristics.txt", skiprows=1)

VGS = data[:, 0]
ID = data[:, 1] * 1000

plt.plot(VGS, ID)
plt.xlabel("Gate-Source Voltage (V)")
plt.ylabel("Drain Current (mA)")
plt.title("2N7002 Transfer Characteristics")
plt.grid(True)

plt.savefig("transfer_graph.png", dpi=300)
plt.show()