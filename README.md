# C++ ODE Solver

## Overview

This project provides an Object-Oriented C++ framework for solving ordinary differential equations (ODEs). It supports solving multiple types of ODE systems with different numerical integration schemes. The solver leverages abstract classes, modularity, and specific system implementations to solve physics-inspired systems and more.

---

## Key Features

- **Supported ODE Systems**:
    - **Coupled Spring-Mass Oscillators**: Models two masses connected by springs.
    - **Forced Duffing Oscillator**: A nonlinear dynamical system exhibiting chaotic behavior.
    - **Lorenz Attractor**: A classic example of a chaotic system.
    - **Van der Pol Oscillator**: A nonlinear system with self-sustaining oscillations.

- **Numerical Integration Schemes**:
    - Forward Euler Method.
    - Runge-Kutta 4th Order (RK4).

---

## Installation

Clone the repository:

```bash
git clone https://github.com/michael1735/C---Part_Final.git
cd C---Part_Final
```

Ensure the project compiles with your C++ compiler. For example, using `g++`:

```bash
g++ main.cpp Solver.cpp -o ODESolver
```

---

## Usage Instructions

### Step 1: Prepare Parameters File

The solver expects a `parameters.txt` file to define the ODE and its parameters. Below is the expected structure:

1. **First Line**:
    ```
    ODE_ID Scheme_ID t_end h
    ```
    - `ODE_ID`: ID of the ODE system you want to solve:
        - `0` - Coupled Spring-Mass System.
        - `1` - Forced Duffing Oscillator.
        - `2` - Lorenz Attractor.
        - `3` - Van der Pol Oscillator.
    - `Scheme_ID`: ID of the numerical integrator:
        - `0` - Forward Euler.
        - `1` - RK4.
    - `t_end`: End time for the simulation.
    - `h`: Time step size.

2. **Other Lines**:
    - Parameters specific to your chosen `ODE_ID`.
    - Initial conditions for the state variables.

#### Example: **`parameters.txt` for Forced Duffing Oscillator**:

```
1 1 20.0 0.01
0.1 1.0 0.3 0.3 1.2
1.0 0.0
```

---

### Step 2: Running the Solver

Compile and run the program:

```bash
./ODESolver
```

On execution, the solver:

1. Reads the `parameters.txt` file.
2. Initializes the selected ODE system and integrator.
3. Solves the ODE system and writes the output to `output.txt`.

---

## Output Format

Results are stored in `output.txt`. Each line contains:

- Simulation time `t`.
- State variables `y` (one column per variable).

Example:

```
0.000000 1.000000 0.000000
0.010000 0.999685 -0.000938
...
20.000000 0.123541 -0.874521
```

---

## Extending the Solver

1. **Adding New ODE Systems**:
    - Derive a new class from the `System` base class and implement:
        - `getNumberOfEquations()`
        - `calculateRHS()` (Right-Hand Side function of the ODE).

2. **Adding New Numerical Methods**:
    - Derive a new class from the `Integrator` base class and implement:
        - `step()` (Advance the solution by one time step).

---

## Example Systems

### **Coupled Spring-Mass Oscillators**

`ODE_ID = 0`  
Equations:
```math
m1 * y1'' + k1 * y1 + k3 * (y1 - y2) = 0
m2 * y2'' + k2 * y2 + k3 * (y2 - y1) = 0
```
Parameters: `m1`, `m2`, `k1`, `k2`, `k3`

### **Forced Duffing Oscillator**

`ODE_ID = 1`  
Equations:
```math
y1' = y2
y2' = -delta * y2 - alpha * y1 - beta * y1^3 + gamma * cos(omega * t)
```
Parameters: `alpha`, `beta`, `delta`, `gamma`, `omega`

### **Lorenz Attractor**

`ODE_ID = 2`  
Equations:
```math
x' = sigma * (y - x)
y' = x * (rho - z) - y
z' = x * y - beta * z
```
Parameters: `sigma`, `rho`, `beta`

### **Van der Pol Oscillator**

`ODE_ID = 3`  
Equations:
```math
x' = y
y' = mu * (1 - x^2) * y - x
```
Parameters: `mu`

---

## Visualizing Results

Python scripts are provided for post-processing and plotting results:

- **`CoupledSpringsPlot.py`**: Visualization script for the `Coupled Spring-Mass Oscillator`.
- **`ForcedDuffingPlot.py`**: Visualization script for the `Forced Duffing Oscillator`.

Ensure you have `matplotlib` and `pandas` installed:

```bash
pip install matplotlib pandas
```

Run the script:

```bash
python CoupledSpringsPlot.py
```

---

## Contact

For any questions, please create an issue in the repository or contact me via GitHub.

---