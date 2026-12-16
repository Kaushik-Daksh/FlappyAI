
import gymnasium as gym
import flappy_bird_gymnasium

from agents.mpc_agent import MPCAgent


SEED = 67
MAX_FRAMES = 6000


def main():

    env = gym.make("FlappyBird-v0", use_lidar=False)
    game = env.unwrapped

    agent = MPCAgent(
        horizon=30,
        beam_width=20
    )

    observation, info = env.reset(seed=SEED)

    frames = 0
    pipes_passed = 0

    while frames < MAX_FRAMES:

        action = agent.choose_action(observation)

        observation, reward, terminated, truncated, info = env.step(action)

        frames += 1

        if reward == 1.0:
            pipes_passed += 1

        if terminated or truncated:

            print("\n--- Actual crash state ---")
            print("Frame:", frames)
            print("Pipes passed:", pipes_passed)
            print("Bird X:", game._player_x)
            print("Bird Y:", game._player_y)
            print("Bird width:", game.PLAYER_WIDTH if hasattr(game, "PLAYER_WIDTH") else 34)
            print("Bird height:", game.PLAYER_HEIGHT if hasattr(game, "PLAYER_HEIGHT") else 24)

            print("\nActual pipes:")

            for index, (upper, lower) in enumerate(
                zip(game._upper_pipes, game._lower_pipes)
            ):
                print(f"Pipe pair {index + 1}")
                print("Upper:", upper)
                print("Lower:", lower)

            print("\nObservation:")
            print(observation)

            break

    env.close()


if __name__ == "__main__":
    main()
