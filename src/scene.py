# UNITS: 1 unit = 1 metre. x = right, y = up, z = forward (runway runs along z).
from ursina import *
import math

GLIDE_SLOPE_DEG = 3      # standard approach angle at real airports
APPROACH_HEIGHT = 600    # metres

def build_aircraft(size=5):
    """Nose points along +z. About 8 units long at size=1."""
    distance = APPROACH_HEIGHT/math.tan(math.radians(GLIDE_SLOPE_DEG))
    root = Entity(position=(0, APPROACH_HEIGHT, -distance), scale=size)

    root.vz = 70
    root.vy = 0

    # fuselage and cockpit window
    Entity(parent=root, model='sphere', color=color.white, scale=(1.2, 1.2, 8))
    Entity(parent=root, model='sphere', color=color.dark_gray,
           scale=(0.9, 0.5, 1.2), position=(0, 0.35, 2.6))

    # swept wings (one cube per side, angled back)
    for side in (-1, 1):
        Entity(parent=root, model='cube', color=color.light_gray,
               scale=(4.6, 0.1, 1.5), position=(side * 2.3, -0.2, -0.2),
               rotation_y=side * 20)

        # engine under each wing
        Entity(parent=root, model='sphere', color=color.gray,
               scale=(0.6, 0.6, 1.6), position=(side * 2.0, -0.6, 0.3))

        # horizontal stabilizer, also swept
        Entity(parent=root, model='cube', color=color.light_gray,
               scale=(1.9, 0.1, 0.8), position=(side * 1.0, 0.3, -3.5),
               rotation_y=side * 20)

    # tail fin
    Entity(parent=root, model='cube', color=color.gray,
           scale=(0.1, 1.8, 1.4), position=(0, 1.2, -3.3))

    return root

def build_runway():
    ground = Entity(
        model='plane',
        scale=(20000, 1, 30000),
        texture='grass',
        texture_scale=(100, 100),
        collider='box'
    )

    runway = Entity(
        model='plane',
        scale=(45, 1, 3000),
        color=color.gray,
        position=(0,0.1,1500)
    )

    aircraft = build_aircraft()

    return {'ground': ground, 'runway': runway, 'aircraft': aircraft}