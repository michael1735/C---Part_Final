import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path
from scipy.integrate import solve_ivp
import numpy as np


def CoupledSprings_calcRHS(t, state, m1, m2, k1, k2, k3):
    x1, v1, x2, v2 = state
    dx1dt = v1
    # Equation for Mass 1
    dv1dt = (-(k1 + k2) * x1 + k2 * x2) / m1
    dx2dt = v2
    # Equation for Mass 2
    dv2dt = (k2 * x1 - (k2 + k3) * x2) / m2
    return [dx1dt, dv1dt, dx2dt, dv2dt]


# 2. Read C++ output data
# Use pathlib for robust path handling
folder = Path(__file__).parent
script_dir = folder / "CoupledSpringMass_output.txt"

# Check if file exists
if not script_dir.exists():
    print(f"Error: File not found at {script_dir}")
    exit()

# Read CSV data (space-separated)
data = pd.read_csv(script_dir, sep=r"\s+", header=None, names=["t", "x1", "v1", "x2", "v2"])

# 3. Set parameters and solve for Reference Solution
# Parameters must match your C++ parameters.txt exactly
params = (1.0, 1.0, 10.0, 2.0, 10.0)  # m1, m2, k1, k2, k3
y0 = [1.0, 0.0, 0.0, 0.0]  # initial conditions: [x1, v1, x2, v2]

# Use t_eval=data["t"] to force SciPy to output results at the exact same time steps as C++
# This allows for direct element-wise subtraction without interpolation.
solution = solve_ivp(
    CoupledSprings_calcRHS,
    [data["t"].min(), data["t"].max()],
    y0,
    method="RK45",
    args=params,
    t_eval=data["t"],
    rtol=1e-10,
    atol=1e-12,
)

# 4. Error Calculation Section
# Calculate absolute error for each variable
error_x1 = np.abs(data["x1"] - solution.y[0])
error_x2 = np.abs(data["x2"] - solution.y[2])

# Combine errors from both masses to evaluate the overall system accuracy
# We care about the maximum error across the ENTIRE system.
total_position_error = np.concatenate((error_x1, error_x2))

# Calculate L_inf (Max) and L_2 (RMS) norms
max_error = np.max(total_position_error)
rms_error = np.sqrt(np.mean(total_position_error**2))

print("=" * 40)
print("Validation Results (Coupled Springs)")
print("=" * 40)
print(f"RMS Error (L2 Norm):   {rms_error:.6e}")
print(f"Max Error (Linf Norm): {max_error:.6e}")
print("=" * 40)

# 5. Plotting Results
fig, ax = plt.subplots(layout="constrained", figsize=(10, 6))

# Plot C++ results (using sparse markers 'x' to avoid clutter)
# markevery=20 draws a marker every 20 points
ax.plot(data["t"], data["x1"], "bx", ms=4, markevery=20, label="C++ Mass 1 (x1)")
ax.plot(data["t"], data["x2"], "rx", ms=4, markevery=20, label="C++ Mass 2 (x2)")

# Plot Reference results (solid lines)
ax.plot(solution.t, solution.y[0], "b-", linewidth=1.0, alpha=0.7, label="Ref Mass 1")
ax.plot(solution.t, solution.y[2], "r-", linewidth=1.0, alpha=0.7, label="Ref Mass 2")

ax.set_title(f"Coupled Spring-Mass Position (Max Error: {max_error:.2e})")
ax.set_xlabel("Time (s)")
ax.set_ylabel("Position (m)")
ax.legend()
ax.grid(True)
# plt.savefig("CoupledSpringMassPositions.png", dpi=300)
plt.show()

# Plotting Velocities
fig2, ax2 = plt.subplots(layout="constrained", figsize=(10, 6))
ax2.plot(data["t"], data["v1"], "bx", ms=4, markevery=20, label="C++ Velocity 1 (v1)")
ax2.plot(data["t"], data["v2"], "rx", ms=4, markevery=20, label="C++ Velocity 2 (v2)")
ax2.plot(solution.t, solution.y[1], "b-", linewidth=1.0, alpha=0.7, label="Ref Velocity 1")
ax2.plot(solution.t, solution.y[3], "r-", linewidth=1.0, alpha=0.7, label="Ref Velocity 2")

ax2.set_title("Coupled Spring-Mass Velocities")
ax2.set_xlabel("Time (s)")
ax2.set_ylabel("Velocity (m/s)")
ax2.legend()
ax2.grid(True)
# plt.savefig("CoupledSpringMassVelocities.png", dpi=300)
plt.show()
