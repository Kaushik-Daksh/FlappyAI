
import gymnasium as gym
import flappy_bird_gymnasium

from agents.predictive_agent import PredictiveAgent


env = gym.make("FlappyBird-v0", use_lidar=False)

observation, info = env.reset(seed=42)
game = env.unwrapped

agent = PredictiveAgent()

for frame in range(1, 100):

    action = agent.choose_action(observation)

    observation, reward, terminated, truncated, info = env.step(action)

    if terminated or truncated:

        print("\n--- Crash Report ---")
        print("Frame:", frame)
        print("Bird X:", game._player_x)
        print("Bird Y:", game._player_y)
        print("Bird velocity:", game._player_vel_y)
        print("Ground Y:", game._ground["y"])

        print("\nUpper pipes:", game._upper_pipes)
        print("Lower pipes:", game._lower_pipes)

        print("\nCrash check:")
        print(game._check_crash())

        break

env.close()
