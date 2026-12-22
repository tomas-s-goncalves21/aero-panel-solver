# Laminar channel flow in Ansys Fluent

First CFD check, done before moving on to airfoils: 2D laminar flow of air between two parallel plates, compared with the analytical solution. This case was run in Ansys Fluent and does not use the panel method code in this repository.

## Setup

| | |
|---|---|
| Software | Ansys Student 2027 R1 (Fluent) |
| Domain | 1 m × 0.1 m, 2D planar |
| Mesh | 5 mm quadrilateral cells, 200 × 20 (about 4000 cells) |
| Fluid | Air, Fluent default properties |
| Model | Steady, laminar |
| Inlet | Uniform velocity, 0.01 m/s |
| Outlet | Pressure outlet |
| Walls | No slip |
| Reynolds number | about 68, based on the channel height |
| Convergence criterion | Residuals below 1e-6 |

## Result

For fully developed laminar flow between parallel plates, the velocity profile is a parabola and the maximum velocity is 1.5 times the mean velocity.

| | Maximum velocity |
|---|---|
| Analytical | 0.0150 m/s |
| Fluent | 0.0149 m/s |

The difference is below 1%.

![Velocity magnitude contours](velocity_contours.png)

The flow enters with a uniform velocity. The boundary layers grow from both walls and the centre accelerates until the profile stops changing.

The solution converged in 49 iterations.

![Scaled residuals](residuals.png)

## Limitations

Only one mesh was tested, so mesh independence has not been checked yet.
