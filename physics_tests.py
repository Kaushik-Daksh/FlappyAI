
# Simplified Flappy Bird physics simulation

gravity = 1
flap_velocity = -9
max_velocity = 10

bird_y = 200
bird_velocity = 0

print("Frame | Bird Y | Velocity")

for frame in range(1, 16):

    # Apply gravity
    if bird_velocity < max_velocity:
        bird_velocity += gravity

    # Update bird position
    bird_y += bird_velocity

    print(
        f"{frame:5} | "
        f"{bird_y:6} | "
        f"{bird_velocity:8}"
    )
