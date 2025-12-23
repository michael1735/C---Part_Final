import matplotlib.pyplot as plt
import pandas as pd
import os
from scipy.integrate import solve_ivp
import numpy as np


def Lorenz_calcRHS(t, state, sigma, rho, beta):
    x, y, z = state
    dxdt = sigma * (y - x)
    dydt = x * (rho - z) - y
    dzdt = x * y - beta * z
    return [dxdt, dydt, dzdt]


# set parameters
params = (10.0, 28.0, 2.666667)
t_span = (0, 50)  # time span for the simulation
y0 = [1.0, 1.0, 1.0]  # initial conditions: [x, y, z]

# Get the directory where the script is located
script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, "Lorenz_output.txt")

data = pd.read_csv(file_path, sep="\s+", header=None, names=["t", "x", "y", "z"])

# solve the Lorenz ODE with solve_ivp
solution = solve_ivp(Lorenz_calcRHS, t_span, y0, method="RK45", args=params, t_eval=data["t"], rtol=1e-10, atol=1e-12)

# Calculate errors
error_x = np.abs(data["x"] - solution.y[0])
error_y = np.abs(data["y"] - solution.y[1])
error_z = np.abs(data["z"] - solution.y[2])
total_position_error = np.concatenate((error_x, error_y, error_z))

# Calculate max error and RMS error
max_error = np.max(total_position_error)
rms_error = np.sqrt(np.mean(total_position_error**2))
print("="*40)
print("Validation Results for Lorenz System:")
print("="*40)
print(f"RMS Error: {rms_error:.6e}")
print(f"Max Error: {max_error:.6e}")
print("=" * 40)

fig, ax = plt.subplots(subplot_kw={"projection": "3d"})
ax.plot(data["x"], data["y"], data["z"], linestyle="--", lw=1.2, color="blue", label="Lorenz C++")
ax.plot(solution.y[0], solution.y[1], solution.y[2], linestyle="-", lw=0.5, color="red", label="Lorenz SciPy")
ax.set_title("Lorenz Attractor")
ax.set_xlabel("X-axis")
ax.set_ylabel("Y-axis")
ax.set_zlabel("Z-axis")
ax.legend()
# plt.savefig("LorenzAttractor.png", dpi=300)

# Time series plot to show divergence
fig2, ax2 = plt.subplots(figsize=(10, 5), layout="constrained")
ax2.plot(data["t"], data["y"], "b--", linewidth=1.2, label="C++ Y vs Time")
ax2.plot(solution.t, solution.y[1], "r-", linewidth=0.5, label="SciPy Solve_ivp Y vs Time")
ax2.set_title("Lorenz System Y Component Over Time")
ax2.set_xlabel("Time (s)")
ax2.set_ylabel("Y Position")
ax2.legend()
ax2.grid()
# plt.savefig("Lorenz_TimeSeries_Check.png", dpi=300)
plt.show()
