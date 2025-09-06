# Lagrangian Formulation of a Simple Pendulum
# Equation of motion: d²θ/dt² + (g/l) * sin(θ) = 0

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# Parameters
g = 9.8  # m/s²
l = 1.0  # m
m = 1.0  # kg

# Initial conditions: theta(0) = 30 degrees, theta_dot(0) = 0
theta0 = np.radians(30)
theta_dot0 = 0.0

# Define the differential equation
def pendulum_equation(t, y):
    # y[0] = theta, y[1] = d(theta)/dt
    dtheta_dt = y[1]
    d2theta_dt2 = -(g / l) * np.sin(y[0])
    return [dtheta_dt, d2theta_dt2]

# Solve the ODE
t_span = (0, 10)  # 10 seconds
t_eval = np.linspace(0, 10, 300)
sol = solve_ivp(pendulum_equation, t_span, [theta0, theta_dot0], t_eval=t_eval, method='RK45')

# Plot the results
plt.figure(figsize=(10, 5))
plt.plot(sol.t, np.degrees(sol.y[0]))
plt.title('Motion of a Nonlinear Pendulum (Lagrangian Solution)')
plt.xlabel('Time (s)')
plt.ylabel('Angle (degrees)')
plt.grid(True)
plt.savefig('pendulum_motion.png')  # Save the plot for your GitHub
plt.show()

# Print the equation of motion
print("The equation of motion derived from the Lagrangian is:")
print("θ̈ + (g / l) * sin(θ) = 0")