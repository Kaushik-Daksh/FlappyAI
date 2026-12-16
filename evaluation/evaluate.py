
import gymnasium as gym
import flappy_bird_gymnasium
import time

from agents.algorithmic_agent import AlgorithmicAgent
from agents.predictive_agent import PredictiveAgent
from agents.mpc_agent import MPCAgent
from agents.mpc_agent_v31 import MPCAgentV31


EPISODES = 30
BASE_SEED = 42
MAX_FRAMES = 6000


def evaluate_agent(env, agent, agent_name):

    scores = []
    frames_survived = []

    frame_limit_count = 0
    game_over_count = 0

    print(f"\n========== {agent_name} ==========")

    start_time = time.perf_counter()

    for episode in range(EPISODES):

        observation, info = env.reset(seed=BASE_SEED + episode)

        pipes_passed = 0
        frames = 0

        while frames < MAX_FRAMES:

            action = agent.choose_action(observation)

            observation, reward, terminated, truncated, info = env.step(action)

            frames += 1

            if reward == 1.0:
                pipes_passed += 1

            if terminated or truncated:
                break

        scores.append(pipes_passed)
        frames_survived.append(frames)

        if frames == MAX_FRAMES:
            status = "Frame limit reached"
            frame_limit_count += 1
        else:
            status = "Game over"
            game_over_count += 1

        print(
            f"Episode {episode + 1}: "
            f"Pipes = {pipes_passed}, "
            f"Frames = {frames}, "
            f"Status = {status}"
        )

    average_score = sum(scores) / EPISODES
    best_score = max(scores)
    worst_score = min(scores)
    average_frames = sum(frames_survived) / EPISODES

    elapsed = time.perf_counter() - start_time

    print(f"\n--- {agent_name} Results ---")
    print(f"Average pipes: {average_score:.2f}")
    print(f"Best pipes: {best_score}")
    print(f"Worst pipes: {worst_score}")
    print(f"Average frames: {average_frames:.2f}")
    print(f"Frame-limit episodes: {frame_limit_count}/{EPISODES}")
    print(f"Game-over episodes: {game_over_count}/{EPISODES}")
    print(f"Total time: {elapsed:.2f} seconds")

    return {
        "name": agent_name,
        "average": average_score,
        "best": best_score,
        "worst": worst_score,
        "frames": average_frames,
        "frame_limits": frame_limit_count,
        "game_overs": game_over_count,
        "time": elapsed,
    }


def main():

    env = gym.make("FlappyBird-v0", use_lidar=False)

    agents = [
        (AlgorithmicAgent(), "Algorithmic Agent v1"),
        (PredictiveAgent(), "Predictive Agent v2"),
        (
            MPCAgent(horizon=30, beam_width=20),
            "MPC Agent v3"
        ),
        (
            MPCAgentV31(horizon=30, beam_width=20),
            "MPC Agent v3.1"
        ),
    ]

    results = []

    for agent, name in agents:
        results.append(evaluate_agent(env, agent, name))

    env.close()

    print("\n========== FINAL COMPARISON ==========")

    print(
        f"{'Metric':<24}"
        f"{'V1':<12}"
        f"{'V2':<12}"
        f"{'V3':<12}"
        f"{'V3.1':<12}"
    )

    print("-" * 72)

    metrics = [
        ("Average pipes", "average", ".2f"),
        ("Best pipes", "best", ".0f"),
        ("Worst pipes", "worst", ".0f"),
        ("Average frames", "frames", ".2f"),
        ("Frame-limit episodes", "frame_limits", ".0f"),
        ("Game-over episodes", "game_overs", ".0f"),
    ]

    for label, key, number_format in metrics:

        values = [
            format(result[key], number_format)
            for result in results
        ]

        print(
            f"{label:<24}"
            f"{values[0]:<12}"
            f"{values[1]:<12}"
            f"{values[2]:<12}"
            f"{values[3]:<12}"
        )

    print("\nTotal evaluation time:")

    for result in results:
        print(f"{result['name']}: {result['time']:.2f}s")


if __name__ == "__main__":
    main()
