import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path
from scipy.integrate import solve_ivp
import numpy as np


def VanDerPol_calcRHS(t, state, mu):
    x, v = state
    dxdt = v
    dvdt = mu * (1 - x**2) * v - x
    return [dxdt, dvdt]


# set parameters
params = 2.0  # mu parameter
t_span = (0, 50)  # time span for the simulation
y0 = [0.1, 0.0]  # initial conditions: [position, velocity]

folder = Path(__file__).parent
script_dir = folder / "output.txt"

data = pd.read_csv(script_dir, sep="\s+", header=None, names=["t", "x", "y"])

# solve the Van der Pol ODE with solve_ivp
solution = solve_ivp(
    VanDerPol_calcRHS, t_span, y0, method="Radau", args=(params,), t_eval=data["t"], rtol=1e-10, atol=1e-12
)

# Calculate error
error_x = np.abs(data["x"] - solution.y[0])
error_y = np.abs(data["y"] - solution.y[1])
error_tot = np.concatenate((error_x, error_y))
max_error = np.max(error_tot)
rms_error = np.sqrt(np.mean(error_tot**2))
print(f"Max Error: {max_error:.6e}")
print(f"RMS Error: {rms_error:.6e}")

# Plotting results
fig, ax = plt.subplots(layout="constrained")
ax.plot(data["t"], data["x"], "b--", linewidth=1.2, label="Position vs Time")
ax.plot(solution.t, solution.y[0], "r-", linewidth=0.5, label="SciPy Solve_ivp Position")
ax.set_title("Van der Pol Oscillator Position")
ax.set_xlabel("Time (s)")
ax.set_ylabel("Position (m)")
ax.legend()
ax.grid()
# plt.savefig("VanDerPolPosition.png", dpi=300)
plt.show()
fig2, ax2 = plt.subplots()
ax2.plot(data["x"], data["y"], "b--", linewidth=1.2, label="Phase Space")
ax2.plot(solution.y[0], solution.y[1], "r-", linewidth=0.5, label="SciPy Solve_ivp Phase Space")
ax2.set_title("Van der Pol Oscillator Phase Space")
ax2.set_xlabel("Position (m)")
ax2.set_ylabel("Velocity (m/s)")
ax2.legend()
ax2.grid()
# plt.savefig("VanDerPolPhaseSpace.png", dpi=300)
plt.show()
