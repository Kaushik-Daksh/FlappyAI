import sys
from pathlib import Path

import gymnasium as gym
import flappy_bird_gymnasium
import time

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from agents.mpc_agent_v31 import MPCAgentV31


SEED = 117
MAX_FRAMES = 6000

env = gym.make(
    "FlappyBird-v0",
    use_lidar=False,
    render_mode="human"
)

observation, info = env.reset(seed=SEED)
agent = MPCAgentV31()

frames = 0
terminated = False
truncated = False

print("V3.1 is playing. Close the game window to stop.")

try:
    while not terminated and not truncated and frames < MAX_FRAMES:

        action = agent.choose_action(observation)

        observation, reward, terminated, truncated, info = env.step(action)

        frames += 1

        if frames % 500 == 0:
            print(
                f"Frames: {frames} | "
                f"Score: {info.get('score', 0)}"
            )

    print("\n========== GAME FINISHED ==========")
    print(f"Frames: {frames}")
    print(f"Pipes passed: {info.get('score', 0)}")

except KeyboardInterrupt:
    print("\nRecording stopped by user.")

finally:
    env.close()
