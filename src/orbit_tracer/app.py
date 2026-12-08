import numpy as np
import pygfx as gfx
from rendercanvas.auto import RenderCanvas, loop

from .config import SimConfig
from .initial import make_disk
from .render import SceneView
from .simulation import Simulation


def main():
    config = SimConfig()
    rng = np.random.default_rng(seed=config.seed)

    pos, vel, mass = make_disk(config, rng)
    sim = Simulation(pos, vel, mass, config)
    view = SceneView(mass)

    canvas = RenderCanvas(size=(1280, 720), title="n-body")
    renderer = gfx.renderers.WgpuRenderer(canvas)

    camera = gfx.PerspectiveCamera(fov=90, aspect=16 / 9, depth_range=(0.5, 5000))
    camera.local.position = (0, 80, 200)
    camera.look_at((0, 0, 0))

    controller = gfx.FlyController(camera, speed=100)
    controller.register_events(renderer)

    def draw():
        sim.advance(config.substeps)
        view.sync(sim)
        renderer.render(view.scene, camera)
        canvas.request_draw()

    canvas.request_draw(draw)
    loop.run()
