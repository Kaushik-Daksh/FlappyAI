
import sys
import time
from pathlib import Path

import gymnasium as gym
import flappy_bird_gymnasium

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from agents.reachability_agent import ReachabilityAgent


SEED = 42
MAX_FRAMES = 6000


def main():

    env = gym.make("FlappyBird-v0", use_lidar=False)

    observation, info = env.reset(seed=SEED)

    agent = ReachabilityAgent()

    total_reward = 0
    frames = 0
    terminated = False
    truncated = False

    decision_time = 0.0
    start_time = time.perf_counter()

    while not terminated and not truncated and frames < MAX_FRAMES:

        decision_start = time.perf_counter()

        action = agent.choose_action(observation)

        decision_time += time.perf_counter() - decision_start

        if action not in (0, 1):
            raise ValueError(f"Invalid action: {action}")

        observation, reward, terminated, truncated, info = (
            env.step(action)
        )

        total_reward += reward
        frames += 1

        if frames % 500 == 0:
            print(
                f"Frame: {frames:4d} | "
                f"Reward: {total_reward:7.2f} | "
                f"Action: {action} | "
                f"Reachability: {agent.last_debug}"
            )

    elapsed = time.perf_counter() - start_time

    print("\n========== V4 SEED 42 TEST ==========")
    print(f"Frames survived: {frames}")
    print(f"Reward: {total_reward:.2f}")
    print(f"Game over: {terminated}")
    print(f"Truncated: {truncated}")
    print(f"Total runtime: {elapsed:.2f} seconds")
    print(
        f"Average decision time: "
        f"{decision_time / frames * 1000:.3f} ms"
    )

    env.close()


if __name__ == "__main__":
    main()
