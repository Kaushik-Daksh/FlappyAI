
import gymnasium as gym
import flappy_bird_gymnasium
import time

from agents.mpc_agent_v31 import MPCAgentV31


SEED = 67
MAX_FRAMES = 6000


def main():

    env = gym.make("FlappyBird-v0", use_lidar=False)

    agent = MPCAgentV31(
        horizon=30,
        beam_width=20
    )

    observation, info = env.reset(seed=SEED)

    frames = 0
    pipes_passed = 0

    start_time = time.perf_counter()

    print("\nTesting MPC Agent V3.1")
    print("Seed:", SEED)

    while frames < MAX_FRAMES:

        action = agent.choose_action(observation)

        observation, reward, terminated, truncated, info = env.step(action)

        frames += 1

        if reward == 1.0:
            pipes_passed += 1

        if frames % 500 == 0:
            print(
                f"Frames: {frames} | "
                f"Pipes: {pipes_passed}"
            )

        if terminated or truncated:
            break

    elapsed = time.perf_counter() - start_time

    print("\n--- Results ---")
    print("Frames survived:", frames)
    print("Pipes passed:", pipes_passed)
    print(f"Time taken: {elapsed:.2f} seconds")

    if frames == MAX_FRAMES:
        print("Result: Frame limit reached.")
    else:
        print("Result: Game over.")

    env.close()


if __name__ == "__main__":
    main()
