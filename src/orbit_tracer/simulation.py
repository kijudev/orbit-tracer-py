import numpy as np

from .config import SimConfig


def gravity(pos, mass, G, softening):
    """Gravity on every body from every other body, all pairs at once."""

    # i2j[i, j] = vector pointing from body i to body j, shape (N, N, 3)
    i2j = pos[None, :, :] - pos[:, None, :]

    # squared distance for every pair, plus softening, shape (N, N)
    d2 = (i2j**2).sum(axis=-1) + softening**2

    # 1/|d|^3: dividing the vector d by |d|^3 gives direction / |d|^2
    invd3 = d2**-1.5

    # A body does not pull towards itself.
    np.fill_diagonal(invd3, 0.0)

    # a_i = G * sum_j m_j * d_ij / |d_ij|^3
    return G * (i2j * (mass[None, :] * invd3)[:, :, None]).sum(axis=1)


class Simulation:
    def __init__(self, pos, vel, mass, config: SimConfig):
        self.pos = pos
        self.vel = vel
        self.mass = mass
        self.config = config
        self.acc = self._acc()

    def _acc(self):
        return gravity(self.pos, self.mass, self.config.G, self.config.softening)

    def step(self):
        """
        One leapfrog (kick-drift-kick) step.
        Leapfrog keeps orbits stable for a long time; plain Euler would make
        planets slowly spiral outward because it gains energy every step.
        Leapfrog is a symplectic integrator, it preserves phase space volume.
        """

        dt = self.config.dt
        self.vel += 0.5 * dt * self.acc
        self.pos += dt * self.vel
        self.acc = self._acc()
        self.vel += 0.5 * dt * self.acc

    def advance(self, steps=1):
        for _ in range(steps):
            self.step()
