from manim import *
import numpy as np


# ==========================================================
# CONSTANTS
# ==========================================================

G = 1.0
c = 1.0
M = 1.0

RS = 2 * G * M / c**2
PHOTON_SPHERE = 1.5 * RS
ISCO = 3 * RS

SCALE = 1.2


# ==========================================================
# POLAR → XY
# ==========================================================

def polar(r, phi):
    return np.array([
        SCALE * r * np.cos(phi),
        SCALE * r * np.sin(phi),
        0
    ])


# ==========================================================
# MASSIVE PARTICLE TRAJECTORY
# ==========================================================

def massive_particle_points(
    r0,
    phi0,
    E,
    L,
    steps=2000,
    dt=0.01
):
    r = r0
    phi = phi0

    dr_sign = -1

    pts = []

    for _ in range(steps):

        if r <= RS:
            break

        dr2 = (
            E**2
            - (1 - RS/r)
            * (1 + L**2/r**2)
        )

        if dr2 < 0:
            dr_sign *= -1
            dr2 = abs(dr2)

        dr = dr_sign * np.sqrt(dr2)

        dphi = L / r**2

        r += dr * dt
        phi += dphi * dt

        pts.append(
            polar(r, phi)
        )

    return pts


# ==========================================================
# PHOTON TRAJECTORY
# ==========================================================

def photon_points(
    r0,
    phi0,
    E,
    L,
    steps=2000,
    dt=0.01
):
    r = r0
    phi = phi0

    dr_sign = -1

    pts = []

    for _ in range(steps):

        if r <= RS:
            break

        dr2 = (
            E**2
            - (1 - RS/r)
            * (L**2/r**2)
        )

        if dr2 < 0:
            dr_sign *= -1
            dr2 = abs(dr2)

        dr = dr_sign * np.sqrt(dr2)

        dphi = L / r**2

        r += dr * dt
        phi += dphi * dt

        pts.append(
            polar(r, phi)
        )

    return pts


# ==========================================================
# PATH OBJECT
# ==========================================================

def make_path(points, color):

    path = VMobject()
    path.set_points_as_corners(points)

    path.set_stroke(
        color=color,
        width=2
    )

    return path


# ==========================================================
# SCENE
# ==========================================================

class BlackHoleSimulation(Scene):

    def construct(self):

        # ----------------------------------------
        # BLACK HOLE
        # ----------------------------------------

        glow = Circle(
            radius=SCALE * RS * 1.2,
            color=GREY,
            fill_opacity=0.2
        )

        horizon = Circle(
            radius=SCALE * RS,
            color=BLACK,
            fill_opacity=1
        )

        photon_ring = Circle(
            radius=SCALE * PHOTON_SPHERE,
            color=YELLOW
        )

        isco_ring = Circle(
            radius=SCALE * ISCO,
            color=GREEN
        )

        self.add(
            glow,
            horizon,
            photon_ring,
            isco_ring
        )

        # ----------------------------------------
        # TRAJECTORIES
        # ----------------------------------------

        blue_pts = massive_particle_points(
            r0=7,
            phi0=0.2,
            E=1.02,
            L=4.0
        )

        red_pts = massive_particle_points(
            r0=6,
            phi0=2.0,
            E=0.99,
            L=2.5
        )

        yellow_pts = photon_points(
            r0=8,
            phi0=np.pi,
            E=1.0,
            L=5.2
        )

        orange_pts = photon_points(
            r0=5,
            phi0=-1,
            E=1.0,
            L=2.65
        )

        # ----------------------------------------
        # PATHS
        # ----------------------------------------

        blue_path = make_path(
            blue_pts,
            BLUE
        )

        red_path = make_path(
            red_pts,
            RED
        )

        yellow_path = make_path(
            yellow_pts,
            YELLOW
        )

        orange_path = make_path(
            orange_pts,
            ORANGE
        )

        # ----------------------------------------
        # DOTS
        # ----------------------------------------

        blue_dot = Dot(
            blue_pts[0],
            color=BLUE
        )

        red_dot = Dot(
            red_pts[0],
            color=RED
        )

        yellow_dot = Dot(
            yellow_pts[0],
            radius=0.04,
            color=YELLOW
        )

        orange_dot = Dot(
            orange_pts[0],
            radius=0.04,
            color=ORANGE
        )

        self.add(
            blue_path,
            red_path,
            yellow_path,
            orange_path
        )

        self.add(
            blue_dot,
            red_dot,
            yellow_dot,
            orange_dot
        )

        # ----------------------------------------
        # ANIMATION
        # ----------------------------------------

        self.play(

            MoveAlongPath(
                blue_dot,
                blue_path
            ),

            MoveAlongPath(
                red_dot,
                red_path
            ),

            MoveAlongPath(
                yellow_dot,
                yellow_path
            ),

            MoveAlongPath(
                orange_dot,
                orange_path
            ),

            run_time=15,
            rate_func=linear
        )

        self.wait()
