from ursina import *
from src.scene import build_runway

app = Ursina()
scene = build_runway()

ec = EditorCamera()
ec.position = scene['aircraft'].position
ec.rotation_x = 45
ec.target_z = -200

start = time.time()

def update():
    scene['aircraft'].z += 70 * time.dt
    ec.position = scene['aircraft'].position 
    if scene['aircraft'].z >= 0:
        print(f"Time passed: {time.time() - start}")
        application.pause()

camera.clip_plane_near = 5
camera.clip_plane_far = 50000
app.run()