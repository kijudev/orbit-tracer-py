import pygfx as gfx

cube = gfx.Mesh(gfx.box_geometry(100, 100, 100), gfx.MeshPhongMaterial(color="#333399"))


def main():
    gfx.show(cube)
