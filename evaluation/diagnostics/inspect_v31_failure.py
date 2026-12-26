
import sys
from pathlib import Path
from collections import deque

import gymnasium as gym
import flappy_bird_gymnasium


# Add the project root to Python's import path.
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from agents.mpc_agent_v31 import MPCAgentV31
from agents.mpc_agent_v33 import MPCAgentV33


SEED = 59
MAX_FRAMES = 6000

HORIZON = 30
BEAM_WIDTH = 20
ALIGNMENT_WEIGHT = 0.025

AGENTS = {
    "V3.1": (MPCAgentV31, {}),
    "V3.3": (
        MPCAgentV33,
        {"alignment_weight": ALIGNMENT_WEIGHT},
    ),
}


def run_diagnostic(version, agent_class, agent_kwargs):

    env = gym.make("FlappyBird-v0", use_lidar=False)

    observation, info = env.reset(seed=SEED)

    agent = agent_class(
        horizon=HORIZON,
        beam_width=BEAM_WIDTH,
        **agent_kwargs,
    )

    agent.debug = True

    history = deque(maxlen=12)
    beam_failures = []

    frames = 0
    terminated = False
    truncated = False

    while not terminated and not truncated and frames < MAX_FRAMES:

        action = agent.choose_action(observation)

        planner_debug = agent.last_debug

        history.append({
            "frame": frames + 1,
            "action": action,
            "observation": observation.copy(),
        })

        if planner_debug and planner_debug["status"] == "beam_empty":

            beam_failures.append({
                "real_frame": frames + 1,
                "action": action,
                "diagnostics": planner_debug,
            })

        observation, reward, terminated, truncated, info = env.step(action)

        frames += 1

    print(f"\n{'=' * 55}")
    print(f"{version} — SEED {SEED}")
    print(f"{'=' * 55}")

    print(f"Frames: {frames}")
    print(f"Score: {info.get('score', 0)}")
    print(f"Game over: {terminated}")
    print(f"Frame limit reached: {frames == MAX_FRAMES}")
    print(f"Beam-search failures: {len(beam_failures)}")

    print("\n========== FINAL DECISIONS ==========")

    for entry in history:

        obs = entry["observation"]

        print(f"\nFrame: {entry['frame']}")
        print(f"Action: {entry['action']}")

        print(
            f"Bird Y: {obs[9] * 512:.2f} | "
            f"Velocity: {obs[10] * 10:.2f}"
        )

        for i in range(0, 9, 3):

            print(
                f"Pipe X: {obs[i] * 288:.2f} | "
                f"Gap top: {obs[i + 1] * 512:.2f} | "
                f"Gap bottom: {obs[i + 2] * 512:.2f}"
            )

    print("\n========== BEAM SEARCH FAILURES ==========")

    if not beam_failures:

        print("No beam-search failures occurred.")

    else:

        for failure in beam_failures:

            debug = failure["diagnostics"]

            print(f"\nReal game frame: {failure['real_frame']}")
            print(f"Emergency action: {debug['emergency_action']}")
            print(f"Bird Y: {debug['bird_y']:.2f}")
            print(f"Velocity: {debug['velocity']:.2f}")
            print(
                "Failed simulated future frame: "
                f"{debug['failure_future_frame']}"
            )

    env.close()

    return {
        "version": version,
        "frames": frames,
        "score": info.get("score", 0),
        "game_over": terminated,
        "frame_limit": frames == MAX_FRAMES,
        "beam_failures": len(beam_failures),
    }


def main():

    results = []

    for version, (agent_class, agent_kwargs) in AGENTS.items():

        results.append(
            run_diagnostic(version, agent_class, agent_kwargs)
        )

    print("\n========== COMPARISON ==========")

    print(
        f"{'Version':<10} "
        f"{'Score':<10} "
        f"{'Frames':<10} "
        f"{'Game over':<12} "
        f"{'Beam failures'}"
    )

    for result in results:

        print(
            f"{result['version']:<10} "
            f"{result['score']:<10} "
            f"{result['frames']:<10} "
            f"{str(result['game_over']):<12} "
            f"{result['beam_failures']}"
        )


if __name__ == "__main__":
    main()
