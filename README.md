# Black Hole Animation

## Overview

A Python-based animation project simulating the trajectories of photons and massive particles around a Schwarzschild black hole.

Developed as part of a Term 3 project at UCL in collaboration with the Department of Mathematics, the project applies concepts from general relativity to calculate particle trajectories and visualise how different initial conditions affect their motion around a black hole.

The animation was accompanied by a group presentation explaining the mathematical methods and physical principles behind the simulation.

## Key Features

- **Schwarzschild black hole:** Models a non-rotating black hole using its Schwarzschild radius.
- **Photon trajectories:** Calculates and visualises the paths of light near the black hole.
- **Massive particle trajectories:** Simulates the motion of particles with non-zero rest mass under different initial conditions.
- **Relativistic orbital features:** Marks the photon sphere and innermost stable circular orbit (ISCO).
- **Numerical simulation:** Calculates radial and angular motion using energy and angular momentum parameters.
- **Animation:** Uses Manim to animate multiple trajectories simultaneously, illustrating the different possible paths around a black hole.

## Physics and Mathematical Background

The simulation uses the Schwarzschild solution to describe the spacetime surrounding a non-rotating, spherically symmetric black hole.

Three important radial distances are highlighted:

- **Event horizon:** The Schwarzschild radius, \(r_s = 2GM/c^2\), marking the boundary beyond which light cannot escape.
- **Photon sphere:** Located at \(r = 1.5r_s\), where photons can theoretically follow circular orbits.
- **ISCO:** The innermost stable circular orbit for massive particles, located at \(r = 3r_s\) for a Schwarzschild black hole.

The trajectories are calculated using expressions involving the conserved energy and angular momentum of each particle, with radial and angular positions updated numerically over successive time steps.

## Technologies Used

- Python
- NumPy
- Manim

## How It Works

The simulation begins by defining the black hole parameters and calculating the characteristic radii.

Separate functions calculate the trajectories of massive particles and photons. Both use the particle's initial position, energy and angular momentum to determine its subsequent radial and angular motion.

The calculated coordinates are converted from polar to Cartesian coordinates before being passed to Manim.

Four trajectories are generated using different initial conditions. Their paths are drawn around the black hole, while coloured markers move along them to create the final animation.

A collaborative project developed by Hiba Ahsen, Armaan Sattar and Demirhan Firat Temur as part of a UCL Term 3 project in collaboration with the Department of Mathematics.

## Repository Contents

| File | Description |
|---|---|
| `paracetamol.py` | Main simulation and Manim animation script |

## Running the Project

Install the required libraries:

```bash
pip install manim numpy
```

Render the animation using:

```bash
manim -pql paracetamol.py BlackHoleSimulation
```

For higher-quality output, replace `-pql` with `-pqh`.

## Project Context

Developed as part of a Term 3 animation project at UCL with the Department of Mathematics, followed by a group presentation explaining the methods and results.
