
import sys
import time
from pathlib import Path

import gymnasium as gym
import flappy_bird_gymnasium


# Add the project root to Python's import path.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from agents.mpc_agent_v33 import MPCAgentV33


EPISODES = 30
BASE_SEED = 42
MAX_FRAMES = 6000

HORIZON = 30
BEAM_WIDTH = 20
ALIGNMENT_WEIGHT = 0.025


def evaluate():

    results = []
    start_time = time.time()

    print("\n========== V3.3 MULTI-EPISODE EVALUATION ==========")
    print(f"Episodes: {EPISODES}")
    print(f"Seeds: {BASE_SEED}–{BASE_SEED + EPISODES - 1}")
    print(f"Horizon: {HORIZON}")
    print(f"Beam width: {BEAM_WIDTH}")
    print(f"Alignment weight: {ALIGNMENT_WEIGHT}")

    for episode in range(EPISODES):

        seed = BASE_SEED + episode

        env = gym.make("FlappyBird-v0", use_lidar=False)
        observation, info = env.reset(seed=seed)

        agent = MPCAgentV33(
            horizon=HORIZON,
            beam_width=BEAM_WIDTH,
            alignment_weight=ALIGNMENT_WEIGHT,
        )

        frames = 0
        total_reward = 0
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
            "frame_limit": frames == MAX_FRAMES,
        })

        env.close()

        print(
            f"Episode {episode + 1:02d}/{EPISODES} | "
            f"Seed: {seed} | "
            f"Pipes: {pipes:3d} | "
            f"Frames: {frames:4d} | "
            f"Game over: {done}"
        )

    elapsed = time.time() - start_time

    pipe_scores = [result["pipes"] for result in results]
    frame_counts = [result["frames"] for result in results]

    average_pipes = sum(pipe_scores) / EPISODES
    average_frames = sum(frame_counts) / EPISODES

    best_score = max(pipe_scores)
    worst_score = min(pipe_scores)

    frame_limit_episodes = sum(
        result["frame_limit"] for result in results
    )

    game_over_episodes = sum(
        result["game_over"] for result in results
    )

    print("\n========== V3.3 EVALUATION SUMMARY ==========")
    print(f"Average pipes: {average_pipes:.2f}")
    print(f"Best score: {best_score}")
    print(f"Worst score: {worst_score}")
    print(f"Average frames: {average_frames:.2f}")
    print(f"Frame-limit episodes: {frame_limit_episodes}/{EPISODES}")
    print(f"Game-over episodes: {game_over_episodes}/{EPISODES}")
    print(f"Total runtime: {elapsed:.2f} seconds")


if __name__ == "__main__":
    evaluate()
