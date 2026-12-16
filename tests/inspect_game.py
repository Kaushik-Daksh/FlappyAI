
import gymnasium as gym
import flappy_bird_gymnasium
import inspect

from agents.algorithmic_agent import AlgorithmicAgent


# Create the environment
env = gym.make(
    "FlappyBird-v0",
    use_lidar=False,
    render_mode="human"
)

observation, info = env.reset()
game = env.unwrapped


# --------------------------------------------------
# 1. Environment information
# --------------------------------------------------

print("\n--- Environment Information ---")

print("Screen dimensions:", game._screen_width, game._screen_height)
print("Player X:", game._player_x)
print("Pipe gap:", game._pipe_gap)
print("Upper pipes:", game._upper_pipes[:2])
print("Observation:", observation)


# --------------------------------------------------
# 2. Physics constants
# --------------------------------------------------

print("\n--- Physics Constants ---")

game_module = inspect.getmodule(type(game))

physics_constants = [
    "PLAYER_ACC_Y",
    "PLAYER_FLAP_ACC",
    "PLAYER_MAX_VEL_Y",
    "PIPE_VEL_X",
]

for constant in physics_constants:
    value = getattr(game_module, constant, "Not found")
    print(f"{constant}: {value}")


# --------------------------------------------------
# 3. Inspect observation calculation
# --------------------------------------------------

print("\n--- Observation Function ---")

print(inspect.getsource(game._get_observation))


# --------------------------------------------------
# 4. Run the algorithmic agent
# --------------------------------------------------

agent = AlgorithmicAgent()

frames = 0
pipes_passed = 0

print("\n--- Starting Game ---")

while True:

    action = agent.choose_action(observation)

    observation, reward, terminated, truncated, info = env.step(action)

    frames += 1

    if reward == 1.0:
        pipes_passed += 1

    if frames % 10 == 0:
        print(
            f"Frame: {frames}, "
            f"Pipe X: {game._upper_pipes[0]['x']}, "
            f"Bird Y: {game._player_y:.2f}, "
            f"Bird velocity: {game._player_vel_y:.2f}"
        )

    if terminated or truncated:
        break


# --------------------------------------------------
# 5. Results
# --------------------------------------------------

print("\n--- Game Results ---")
print("Pipes passed:", pipes_passed)
print("Frames survived:", frames)

env.close()
