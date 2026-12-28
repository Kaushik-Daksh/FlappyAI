import gymnasium as gym
import flappy_bird_gymnasium


def main():
    env = gym.make(
        "FlappyBird-v0",
        use_lidar=False,
    )

    try:
        observation, info = env.reset(seed=42)

        print("========== ENVIRONMENT DETAILS ==========")
        print("Observation space:", env.observation_space)
        print("Action space:", env.action_space)

        print("\n========== FIRST OBSERVATION ==========")
        print("Type:", type(observation))
        print("Shape:", observation.shape)
        print("Values:")

        for index, value in enumerate(observation):
            print(f"Feature {index}: {value}")

        print("\n========== AFTER ONE STEP ==========")
        next_observation, reward, terminated, truncated, info = (
            env.step(0)
        )

        print("Next observation:", next_observation)
        print("Reward:", reward)
        print("Terminated:", terminated)
        print("Truncated:", truncated)

    finally:
        env.close()


if __name__ == "__main__":
    main()