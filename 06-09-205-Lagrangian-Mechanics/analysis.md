# Lagrangian Analysis: The Simple Pendulum

## Concept
The Lagrangian formulation (L = T - V) provides a powerful alternative to Newtonian mechanics for deriving equations of motion, especially in systems with constraints.

## Problem Solved
Derived the equation of motion for a simple pendulum using the Euler-Lagrange equation.

**Generalized Coordinate:** θ (angle)
**Kinetic Energy (T):** (1/2) * m * l² * θ̇²
**Potential Energy (V):** -m * g * l * cos(θ)
**Lagrangian (L):** (1/2) * m * l² * θ̇² + m * g * l * cos(θ)

**Euler-Lagrange Equation:**
d/dt(∂L/∂θ̇) - ∂L/∂θ = 0
Result: θ̈ + (g / l) * sin(θ) = 0

## Assumption Hunt

| Assumption | Breakdown |
| :--- | :--- |
| **Holonomic Constraints** | Fails for non-integrable constraints (e.g., rolling without slipping on a curved surface). |
| **Conservative Forces** | Fails in the presence of dissipative forces like friction. Requires adding generalized forces (Q_j). |
| **Newtonian Framework** | Fails at relativistic speeds. Requires a relativistic Lagrangian. |