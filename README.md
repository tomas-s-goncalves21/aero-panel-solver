# aero-panel-solver

A 2D panel method for airfoils, written from scratch in Python. The long-term goal is a 3D vortex lattice solver applied to a FishBAC morphing wing.

![NACA 0012 results](images/naca0012_results.png)

## What it does

For any NACA 4-digit airfoil, the solver computes:

- the pressure coefficient (Cp) along the surface
- the lift coefficient (CL), calculated in two ways: from the circulation and from the pressure distribution
- the CL curve against angle of attack, compared with thin airfoil theory

## Method

This is a Hess-Smith type panel method:

1. The airfoil surface is divided into straight panels, with more panels near the leading and trailing edges.
2. Each panel has its own constant source strength, and all panels share one vortex strength.
3. The flow cannot cross the surface, which gives one equation per panel.
4. The Kutta condition at the trailing edge gives the last equation.
5. The linear system is solved for the source and vortex strengths, which give the surface velocity, Cp and CL.

## Results

NACA 0012 with 198 panels:

| Angle of attack | CL (circulation) | CL (pressure) | Thin airfoil theory (2πα) |
|---|---|---|---|
| 0° | 0.000 | 0.000 | 0.000 |
| 5° | 0.605 | 0.603 | 0.548 |
| 10° | 1.205 | 1.201 | 1.097 |

Thin airfoil theory ignores thickness, so a higher CL is expected for a 12% thick airfoil in inviscid flow.

Effect of the number of panels, NACA 0012 at 5°:

| Panels | CL (circulation) | CL (pressure) |
|---|---|---|
| 48 | 0.609 | 0.601 |
| 98 | 0.607 | 0.602 |
| 198 | 0.605 | 0.603 |
| 398 | 0.604 | 0.603 |

## How to run

```
pip install -r requirements.txt
python main.py
```

The airfoil, number of points and angle of attack are set at the top of `main.py`. For the NACA 0012 results above, use `m, p, t = 0, 0, 0.12`.

## Repository structure

```
aero-panel-solver/
├── main.py                          Runs the full analysis and plots the results
├── panel_method/
│   ├── airfoil.py                   NACA 4-digit airfoil coordinates
│   ├── panels.py                    Panel midpoints, lengths, angles, normals and tangents
│   ├── panel_influence_function.py  Velocity induced by one source and vortex panel
│   └── solver.py                    Builds and solves the linear system, computes Cp and CL
├── examples/
│   └── naca0012.py                  First standalone script that draws the NACA 0012
├── validation/
│   └── channel_flow/                Laminar channel flow in Ansys Fluent
├── images/                          Figures used in this README
└── requirements.txt                 Python packages needed
```

Each file in `panel_method` has a small test that can be run from the main folder, for example:

```
python -m panel_method.solver
```

## Limitations

The flow is assumed to be inviscid and incompressible, so the solver does not predict friction drag, flow separation or stall. At high angles of attack the real CL is lower than the one calculated here.

## Validation

- [Laminar channel flow in Ansys Fluent](validation/channel_flow/README.md): a first CFD check against an analytical solution. It does not test the panel method.

## Next steps

- [ ] Compare the NACA 0012 with Ansys Fluent and experimental data
- [ ] 3D vortex lattice method
- [ ] FishBAC morphing wing
- [ ] Optimisation over several wing configurations
