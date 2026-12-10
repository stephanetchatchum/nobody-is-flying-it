from ursina import *
from src.scene import build_runway

app = Ursina()
scene = build_runway()

ec = EditorCamera()
ec.position = scene['aircraft'].position
ec.rotation_x = 30

camera.clip_plane_near = 5
camera.clip_plane_far = 50000
app.run()