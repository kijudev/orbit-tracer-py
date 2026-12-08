import numpy as np
import pygfx as gfx

from .simulation import Simulation


class SceneView:
    """The pygfx scene for a simulation: a sun at body 0, planets for the rest."""

    def __init__(self, mass):
        n_planets = len(mass) - 1

        self.scene = gfx.Scene()
        self.scene.add(gfx.AmbientLight("#ffffff", 0.05))

        self.sun = gfx.Mesh(
            gfx.sphere_geometry(radius=4, width_segments=48, height_segments=24),
            gfx.MeshBasicMaterial(color="#fff0c7"),
        )
        self.scene.add(self.sun)
        self.sun.add(gfx.PointLight("#fff0c7", intensity=4, decay=0))

        # Instanced planet meshes - each planet gets its own transform.
        self.planets = gfx.InstancedMesh(
            gfx.sphere_geometry(radius=1, width_segments=24, height_segments=12),
            gfx.MeshPhongMaterial(color="#9aa0b0"),
            n_planets,
        )
        self.scene.add(self.planets)

        # Visual radius grows with the cube root of mass.
        planet_radius = 0.4 + 0.8 * np.cbrt(mass[1:])

        # One 4x4 matrix per planet. Only the diagonal (scale) and the
        # translation are used; no rotation needed for plain spheres.
        # pygfx stores instance matrices transposed, so the translation
        # goes in the last row rather than the last column.
        buf = self.planets.instance_buffer
        self.mat = buf.data["matrix"]
        self.mat[:] = 0.0
        self.mat[:, 0, 0] = planet_radius
        self.mat[:, 1, 1] = planet_radius
        self.mat[:, 2, 2] = planet_radius
        self.mat[:, 3, 3] = 1.0
        buf.update_full()

    def sync(self, sim: Simulation):
        """Copy the simulation state into the scene objects."""
        self.sun.local.position = tuple(sim.pos[0])
        self.mat[:, 3, :3] = sim.pos[1:]
        self.planets.instance_buffer.update_full()
