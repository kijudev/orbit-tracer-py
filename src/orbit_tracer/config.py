from dataclasses import dataclass


@dataclass(frozen=True)
class SimConfig:
    n: int = 100
    G: float = 1.0
    sun_mass: float = 1000.0
    dt: float = 0.01
    substeps: int = 4
    softening: float = 0.5
    seed: int = 1
