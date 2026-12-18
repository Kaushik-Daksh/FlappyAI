
import gymnasium as gym
import flappy_bird_gymnasium

from collections import deque
from agents.mpc_agent_v31 import MPCAgentV31


SEED = 117
MAX_FRAMES = 6000

env = gym.make("FlappyBird-v0", use_lidar=False)

observation, info = env.reset(seed=SEED)
agent = MPCAgentV31(horizon=60, beam_width=100)
agent.debug = True

game = env.unwrapped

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

    if planner_debug["status"] == "beam_empty":
        beam_failures.append({
            "real_frame": frames + 1,
            "action": action,
            "diagnostics": planner_debug,
        })

    observation, reward, terminated, truncated, info = env.step(action)

    frames += 1

print("\n========== FINAL DECISIONS BEFORE COLLISION ==========")
print(f"Seed: {SEED}")
print(f"Frames: {frames}")
print(f"Score: {info.get('score', 0)}")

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

print("\n========== MPC BEAM SEARCH FAILURES ==========")

if not beam_failures:
    print("No beam-search failures occurred.")
else:
    for failure in beam_failures:

        debug = failure["diagnostics"]

        print(f"\nReal game frame: {failure['real_frame']}")
        print(f"Emergency action: {debug['emergency_action']}")
        print(f"Bird Y: {debug['bird_y']:.2f}")
        print(f"Velocity: {debug['velocity']:.2f}")
        print(f"Failed simulated future frame: {debug['failure_future_frame']}")

        print("\nBeam history:")
        print("Future frame | Beam before | Candidates remaining")

        for step in debug["beam_history"]:
            print(
                f"{step['future_frame']:12} | "
                f"{step['beam_before']:11} | "
                f"{step['candidates_after_filtering']:20}"
            )

print("\n========== ACTUAL ENVIRONMENT STATE ==========")
print(f"Bird X: {game._player_x}")
print(f"Bird Y: {game._player_y}")
print(f"Bird velocity: {game._player_vel_y}")

for index, (upper, lower) in enumerate(
    zip(game._upper_pipes, game._lower_pipes),
    start=1
):
    print(
        f"Pipe pair {index}: "
        f"X={upper['x']}, "
        f"Upper Y={upper['y']}, "
        f"Lower Y={lower['y']}"
    )

env.close()
