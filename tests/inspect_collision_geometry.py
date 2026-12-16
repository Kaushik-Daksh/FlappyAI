
import gymnasium as gym
import flappy_bird_gymnasium
import inspect

env = gym.make("FlappyBird-v0", use_lidar=False)

observation, info = env.reset()
game = env.unwrapped

game_module = inspect.getmodule(type(game))

print("\n--- Collision Geometry ---")

attributes = [
    "PLAYER_WIDTH",
    "PLAYER_HEIGHT",
    "PIPE_WIDTH",
    "PIPE_HEIGHT",
]

for name in attributes:
    value = getattr(game_module, name, "Not found")
    print(f"{name}: {value}")

print("\n--- Environment State ---")

print("Bird X:", game._player_x)
print("Bird Y:", game._player_y)
print("Upper pipes:", game._upper_pipes)
print("Lower pipes:", game._lower_pipes)

print("\n--- Collision Function ---")

print(inspect.getsource(game._check_crash))

env.close()
