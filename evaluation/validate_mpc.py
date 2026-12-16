
import gymnasium as gym
import flappy_bird_gymnasium
import time

from agents.mpc_agent import MPCAgent
from agents.mpc_agent_v31 import MPCAgentV31


NUM_EPISODES = 30
BASE_SEED = 100
MAX_FRAMES = 6000


def evaluate_agent(name, agent_class):

    results = []
    start_time = time.time()

    for episode in range(NUM_EPISODES):

        seed = BASE_SEED + episode

        env = gym.make("FlappyBird-v0", use_lidar=False)
        observation, info = env.reset(seed=seed)

        agent = agent_class()

        frames = 0
        pipes = 0
        terminated = False
        truncated = False

        while not terminated and not truncated and frames < MAX_FRAMES:

            action = agent.choose_action(observation)

            observation, reward, terminated, truncated, info = env.step(action)

            frames += 1
            pipes = info.get("score", pipes)

        status = (
            "Frame limit reached"
            if frames >= MAX_FRAMES
            else "Game over"
        )

        results.append({
            "pipes": pipes,
            "frames": frames,
            "status": status,
        })

        print(
            f"Episode {episode + 1}: "
            f"Pipes = {pipes}, "
            f"Frames = {frames}, "
            f"Status = {status}"
        )

        env.close()

    elapsed = time.time() - start_time

    pipe_scores = [result["pipes"] for result in results]
    frame_counts = [result["frames"] for result in results]

    frame_limit_count = sum(
        result["status"] == "Frame limit reached"
        for result in results
    )

    print(f"\n--- {name} Results ---")
    print(f"Average pipes: {sum(pipe_scores) / NUM_EPISODES:.2f}")
    print(f"Best pipes: {max(pipe_scores)}")
    print(f"Worst pipes: {min(pipe_scores)}")
    print(f"Average frames: {sum(frame_counts) / NUM_EPISODES:.2f}")
    print(f"Frame-limit episodes: {frame_limit_count}/{NUM_EPISODES}")
    print(f"Game-over episodes: {NUM_EPISODES - frame_limit_count}")
    print(f"Total time: {elapsed:.2f} seconds")

    return results


if __name__ == "__main__":

    print("\n========== MPC Agent v3 — Validation ==========")
    v3_results = evaluate_agent("MPC Agent v3", MPCAgent)

    print("\n========== MPC Agent v3.1 — Validation ==========")
    v31_results = evaluate_agent("MPC Agent v3.1", MPCAgentV31)

    print("\n========== VALIDATION COMPARISON ==========")
    print(f"{'Metric':<25}{'V3':<15}{'V3.1':<15}")
    print("-" * 55)

    for metric, key in [
        ("Average pipes", "pipes"),
        ("Average frames", "frames"),
    ]:
        v3_average = sum(r[key] for r in v3_results) / NUM_EPISODES
        v31_average = sum(r[key] for r in v31_results) / NUM_EPISODES

        print(f"{metric:<25}{v3_average:<15.2f}{v31_average:<15.2f}")

    v3_survivals = sum(r["status"] == "Frame limit reached" for r in v3_results)
    v31_survivals = sum(r["status"] == "Frame limit reached" for r in v31_results)

    print(f"{'Frame-limit episodes':<25}{v3_survivals:<15}{v31_survivals:<15}")
