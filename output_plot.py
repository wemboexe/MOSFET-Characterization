import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt(
    "2N7002_Output_Characteristics.txt",
    skiprows=1,
    comments="Step"
)

gate_voltages = [1.5, 1.75, 2.0, 2.25, 2.5]
curves = np.split(data, 5)

for gate, curve in zip(gate_voltages, curves):
    VDS = curve[:, 0]
    ID = curve[:, 1] * 1000
    plt.plot(VDS, ID, label=f"VGS = {gate} V")

plt.xlabel("Drain-Source Voltage (V)")
plt.ylabel("Drain Current (mA)")
plt.title("2N7002 Output Characteristics")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("output_graph.png", dpi=300)
plt.show()