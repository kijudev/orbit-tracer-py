import numpy as np

from .config import SimConfig


def make_disk(config: SimConfig, rng: np.random.Generator):
    """
    A heavy sun at the origin with N-1 light bodies on circular orbits.

    Returns (pos, vel, mass). State arrays have one row per body, columns
    are x, y, z. pygfx uses y as "up", so orbits lie in the x-z plane.
    """

    n = config.n

    pos = np.zeros((n, 3))
    vel = np.zeros((n, 3))
    mass = np.empty(n)

    mass[0] = config.sun_mass
    mass[1:] = rng.uniform(0.01, 1.0, n - 1)

    # Orbit radius:
    r = rng.uniform(15, 120, n - 1)

    # Where on the orbit each body starts:
    angle = rng.uniform(0, 2 * np.pi, n - 1)

    pos[1:, 0] = r * np.cos(angle)
    pos[1:, 2] = r * np.sin(angle)

    # Slight vertical scatter - of plane bodies.
    pos[1:, 1] = rng.normal(0, 1.0, n - 1)

    # Circular orbit speed: gravity provides centripetal force,
    # G*M / r^2 = v^2 / r
    # v = sqrt(G*M/r).
    # Direction is perpendicular to the radius in the x-z plane: (-sin, 0, cos).
    v = np.sqrt(config.G * config.sun_mass / r)
    vel[1:, 0] = -v * np.sin(angle)
    vel[1:, 2] = v * np.cos(angle)

    # Give the sun the opposite total momentum so the system's centre
    # of mass stays put instead of slowly drifting off screen.
    vel[0] = -(mass[1:, None] * vel[1:]).sum(axis=0) / mass[0]

    return pos, vel, mass
