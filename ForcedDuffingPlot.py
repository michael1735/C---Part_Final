import matplotlib.pyplot as plt
import pandas as pd
import os
import numpy as np
from scipy.integrate import solve_ivp

# Load data from C++ output
script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, "duffing_output.txt")
data = pd.read_csv(file_path, sep="\s+", header=None, names=["t", "x", "v"])


def ForcedDuffing_calcRHS(t, state, alpha, beta, delta, gamma, omega):
    x, v = state
    dxdt = v
    dvdt = -delta * v - alpha * x - beta * x**3 + gamma * np.cos(omega * t)
    return [dxdt, dvdt]


params = (0.1, 1.0, 0.3, 0.3, 1.2)
y0 = [1.0, 0.0]

# Solve for reference solution using solve_ivp
solution = solve_ivp(
    ForcedDuffing_calcRHS,
    [data["t"].min(), data["t"].max()],
    y0,
    args=params,
    method="RK45",
    t_eval=data["t"],
    rtol=1e-10,
    atol=1e-12,
)

# Calculate errors
error = np.abs(data["x"] - solution.y[0])
rms_error = np.sqrt(np.mean(error**2))
max_error = np.max(error)

print(f"RMS Error: {rms_error:.6e}")
print(f"Max Error: {max_error:.6e}")

# Time series
plt.figure(figsize=(10, 6))
plt.plot(data["t"], data["x"], "r--", linewidth=2, label="C++ (Forward Euler)")
plt.plot(solution.t, solution.y[0], "k-", linewidth=1, alpha=0.7, label="Python Reference (RK45)")
plt.title(f"Validation: Forced Duffing Position (Max Error = {max_error:.2e})")
plt.xlabel("Time (s)")
plt.ylabel("Position (x)")
plt.legend()
plt.grid(True)
# plt.savefig("ForcedDuffingPosition.png", dpi=300)
plt.show()

# Phase space
plt.figure(figsize=(8, 8))
# C++ phase space
plt.plot(data["x"], data["v"], "r--", linewidth=1.5, label="C++ Phase Space")
# Python reference trajectory (black solid line)
plt.plot(solution.y[0], solution.y[1], "k-", linewidth=0.8, alpha=0.7, label="Python Reference")

plt.title("Validation: Forced Duffing Phase Space")
plt.xlabel("Position (x)")
plt.ylabel("Velocity (v)")
plt.legend()
plt.grid(True)
# plt.savefig("ForcedDuffingPhaseSpace.png", dpi=300)
plt.show()
