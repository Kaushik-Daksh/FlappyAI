
import sys
import time
from pathlib import Path

import gymnasium as gym
import flappy_bird_gymnasium


# Add the project root to Python's import path.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from agents.mpc_agent_v32 import MPCAgentV32


EPISODES = 30
BASE_SEED = 42
MAX_FRAMES = 6000

HORIZON = 30
BEAM_WIDTH = 20


def evaluate():
    results = []
    start_time = time.time()

    for episode in range(EPISODES):
        seed = BASE_SEED + episode

        env = gym.make("FlappyBird-v0", use_lidar=False)
        observation, info = env.reset(seed=seed)

        agent = MPCAgentV32(
            horizon=HORIZON,
            beam_width=BEAM_WIDTH,
        )

        total_reward = 0
        frames = 0
        done = False
        truncated = False

        while not done and not truncated and frames < MAX_FRAMES:
            action = agent.choose_action(observation)

            observation, reward, done, truncated, info = env.step(action)

            total_reward += reward
            frames += 1

        pipes = info.get("score", 0)

        results.append({
            "seed": seed,
            "pipes": pipes,
            "frames": frames,
            "reward": total_reward,
            "game_over": done,
        })

        env.close()

        print(
            f"Episode {episode + 1:02d}/{EPISODES} | "
            f"Seed: {seed} | "
            f"Pipes: {pipes} | "
            f"Frames: {frames} | "
            f"Game over: {done}"
        )

    elapsed = time.time() - start_time

    pipe_scores = [result["pipes"] for result in results]
    frame_scores = [result["frames"] for result in results]

    print("\n========== V3.2 EVALUATION RESULTS ==========")
    print(f"Horizon: {HORIZON}")
    print(f"Beam width: {BEAM_WIDTH}")
    print(f"Episodes: {EPISODES}")
    print(f"Average pipes: {sum(pipe_scores) / EPISODES:.2f}")
    print(f"Best pipes: {max(pipe_scores)}")
    print(f"Worst pipes: {min(pipe_scores)}")
    print(f"Average frames: {sum(frame_scores) / EPISODES:.2f}")
    print(
        f"Frame-limit episodes: "
        f"{sum(f == MAX_FRAMES for f in frame_scores)}/{EPISODES}"
    )
    print(
        f"Game-over episodes: "
        f"{sum(r['game_over'] for r in results)}/{EPISODES}"
    )
    print(f"Runtime: {elapsed:.2f} seconds")


if __name__ == "__main__":
    evaluate()
