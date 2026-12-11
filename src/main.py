from ursina import *
from src.scene import build_runway

app = Ursina()
scene = build_runway()

ec = EditorCamera()
ec.position = scene['aircraft'].position
ec.rotation_x = 45
ec.target_z = -200

g = 9.81

start = time.time()

def update():
    scene['aircraft'].z += scene['aircraft'].vz * time.dt
    scene['aircraft'].vy = scene['aircraft'].vy - g * time.dt
    scene['aircraft'].y += scene['aircraft'].vy * time.dt
    ec.position = scene['aircraft'].position 
    if scene['aircraft'].z >= 0:
        print(f"Time passed: {time.time() - start}")
        application.pause()

    if scene['aircraft'].y <= 0:
        scene['aircraft'].y = 0
        print(f"Time passed: {time.time() - start}\nSpeed: {scene['aircraft'].vy}")
        application.pause()

camera.clip_plane_near = 5
camera.clip_plane_far = 50000
app.run()