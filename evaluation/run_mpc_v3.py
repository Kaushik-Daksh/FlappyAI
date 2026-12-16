
import gymnasium as gym
import flappy_bird_gymnasium
import time

from agents.mpc_agent import MPCAgent


MAX_FRAMES = 6000


def main():

    env = gym.make("FlappyBird-v0", use_lidar=False)

    agent = MPCAgent(
        horizon=30,
        beam_width=20
    )

    observation, info = env.reset(seed=42)

    frames = 0
    pipes_passed = 0

    start_time = time.perf_counter()

    print("\nTesting MPC Agent v3")
    print("Seed: 42")
    print("Horizon: 30")
    print("Beam width: 20")
    print("Maximum frames:", MAX_FRAMES)

    while frames < MAX_FRAMES:

        action = agent.choose_action(observation)

        observation, reward, terminated, truncated, info = env.step(action)

        frames += 1

        if reward == 1.0:
            pipes_passed += 1

        if frames % 500 == 0:
            elapsed = time.perf_counter() - start_time

            print(
                f"Frames: {frames} | "
                f"Pipes: {pipes_passed} | "
                f"Elapsed: {elapsed:.2f}s"
            )

        if terminated or truncated:
            break

    elapsed = time.perf_counter() - start_time

    print("\n--- Results ---")
    print("Frames survived:", frames)
    print("Pipes passed:", pipes_passed)
    print(f"Time taken: {elapsed:.2f} seconds")
    print(f"Time per frame: {elapsed / frames:.5f} seconds")

    if frames == MAX_FRAMES:
        print("Result: Reached evaluation frame limit.")
    else:
        print("Result: Game terminated.")

    env.close()


if __name__ == "__main__":
    main()
