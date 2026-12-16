import random

from ursina import Entity, Text, Ursina, Vec3, camera, color, destroy, held_keys, time, window


app = Ursina()
window.title = "도심 질주 - 3D 오토바이"
window.size = (1000, 700)
window.color = color.rgb(125, 165, 186)
camera.position = (0, 8, -17)
camera.look_at(Vec3(0, 0, 30))
camera.fov = 78

Entity(model="plane", scale=(300, 1, 240), position=(0, -0.3, 90), color=color.rgb(74, 105, 78))
Entity(model="cube", scale=(14, 0.25, 240), position=(0, -0.12, 90), color=color.rgb(52, 57, 59))
for x in (-6.8, 6.8):
    Entity(model="cube", scale=(0.18, 0.04, 240), position=(x, 0.03, 90), color=color.rgb(222, 188, 118))

road_marks = []
for z in range(-10, 125, 10):
    for x in (-2.33, 2.33):
        road_marks.append(Entity(
            model="cube", scale=(0.12, 0.04, 4), position=(x, 0.035, z),
            color=color.rgb(220, 216, 194)
        ))

bike = Entity(position=(0, 0, 0))
Entity(parent=bike, model="cube", scale=(0.72, 0.55, 1.8), position=(0, 0.8, 0),
       color=color.rgb(205, 79, 48))
Entity(parent=bike, model="cube", scale=(0.9, 0.12, 0.16), position=(0, 1.05, 0.55),
       color=color.rgb(224, 194, 123))
Entity(parent=bike, model="sphere", scale=(0.48, 0.52, 0.48), position=(0, 1.55, -0.2),
       color=color.rgb(35, 44, 43))
for z in (-0.78, 0.78):
    Entity(parent=bike, model="sphere", scale=(0.48, 0.52, 0.32), position=(0, 0.34, z),
           color=color.rgb(24, 27, 27))

hud = Text(position=(-0.86, 0.45), scale=1.3, color=color.white)
help_text = Text(
    text="STEER: ARROWS / A D    ACCEL: SPACE    BRAKE: SHIFT    RESET: R",
    position=(-0.48, -0.46), scale=0.85, color=color.white
)
game_over_text = Text(
    text="CRASHED\nPRESS R TO RESTART", origin=(0, 0), scale=2,
    color=color.rgb(255, 220, 165), background=True
)
game_over_text.enabled = False

traffic = []
player_speed = 24.0
distance = 0.0
spawn_timer = 1.0
game_over = False


def create_car():
    x = random.choice((-4.5, 0, 4.5))
    car = Entity(position=(x, 0, 105))
    paint = random.choice((
        color.rgb(85, 125, 114), color.rgb(184, 107, 71),
        color.rgb(103, 125, 151), color.rgb(173, 151, 91)
    ))
    Entity(parent=car, model="cube", scale=(1.9, 1.25, 3.8), position=(0, 0.85, 0), color=paint)
    Entity(parent=car, model="cube", scale=(1.35, 0.55, 1.45), position=(0, 1.65, 0.15),
           color=color.rgb(155, 190, 188))
    for wheel_z in (-1.15, 1.15):
        for wheel_x in (-0.98, 0.98):
            Entity(parent=car, model="sphere", scale=(0.25, 0.55, 0.65),
                   position=(wheel_x, 0.38, wheel_z), color=color.rgb(24, 27, 27))
    traffic.append(car)


def reset_game():
    global player_speed, distance, spawn_timer, game_over
    for car in traffic:
        destroy(car)
    traffic.clear()
    bike.x = 0
    player_speed, distance, spawn_timer = 24.0, 0.0, 0.8
    game_over = False
    game_over_text.enabled = False


def input(key):
    if key == "r" and game_over:
        reset_game()


def update():
    global player_speed, distance, spawn_timer, game_over
    dt = time.dt
    if game_over:
        return

    steering = held_keys["right arrow"] + held_keys["d"] - held_keys["left arrow"] - held_keys["a"]
    bike.x = max(-5.1, min(5.1, bike.x + steering * 8 * dt))
    if held_keys["space"]:
        player_speed = min(58, player_speed + 22 * dt)
    elif held_keys["shift"]:
        player_speed = max(8, player_speed - 38 * dt)
    else:
        player_speed += (24 - player_speed) * min(1, dt * 0.25)

    distance += player_speed * dt
    spawn_timer -= dt
    if spawn_timer <= 0:
        create_car()
        spawn_timer = random.uniform(1.0, 1.6)

    for mark in road_marks:
        mark.z -= player_speed * dt
        if mark.z < -14:
            mark.z += 135
    for car in traffic[:]:
        car.z -= player_speed * dt
        if abs(car.z) < 2.6 and abs(car.x - bike.x) < 1.9:
            game_over = True
            game_over_text.enabled = True
        elif car.z < -12:
            destroy(car)
            traffic.remove(car)

    hud.text = f"DISTANCE  {int(distance)} m      SPEED  {int(player_speed)} km/h"


app.run()
