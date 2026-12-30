# 2N7002 MOSFET Electrical Characterization

## Project Overview

This project investigates the electrical behavior of a 2N7002 N-channel MOSFET using LTspice circuit simulations and Python data analysis.

## Tools and Technologies

- LTspice
- Python
- NumPy
- Matplotlib
- GitHub

## Experiment 1: Transfer Characteristics

The gate-source voltage (VGS) was swept from 0 V to 5 V in 0.05 V increments while maintaining a constant drain-source voltage (VDS) of 0.1 V.

![Transfer Characteristics](transfer_graph.png)

### Results

- Noticeable conduction began around 1.5–1.6 V.
- Drain current reached approximately 46.18 mA at VGS = 5 V.
- Calculated on-resistance at VGS = 5 V was approximately 2.17 ohms.

## Experiment 2: Output Characteristics

The drain-source voltage was swept from 0 V to 1 V in 0.01 V increments at five gate voltages ranging from 1.5 V to 2.5 V.

![Output Characteristics](output_graph.png)

### Results

- Higher gate voltages produced greater drain currents.
- The linear and saturation regions were observed.
- At VGS = 2.5 V, the saturation current was approximately 62 mA.

## Reproducing the Results

Install the required Python libraries:

```bash
py -m pip install numpy matplotlib
```

Run the analysis scripts:

```bash
py transfer_plot.py
py output_plot.py
```

The LTspice schematics and exported simulation data are included in this repository.

## Skills Developed

- Semiconductor device characterization
- Circuit design and simulation
- DC sweep analysis
- MOSFET operating region analysis
- Python data processing and visualization
- Technical documentation and version control

## Conclusion

The simulations demonstrate how gate-source and drain-source voltages influence MOSFET drain current and operating regions.

All results are simulation-based and have not been independently validated through physical laboratory measurements.
