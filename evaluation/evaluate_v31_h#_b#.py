
import gymnasium as gym
import flappy_bird_gymnasium
import time

from agents.mpc_agent_v31 import MPCAgentV31


EPISODES = 30
BASE_SEED = 42
MAX_FRAMES = 6000

HORIZON = 30
BEAM_WIDTH = 100


def main():
    env = gym.make("FlappyBird-v0", use_lidar=False)

    agent = MPCAgentV31(
        horizon=HORIZON,
        beam_width=BEAM_WIDTH,
    )

    scores = []
    frames_survived = []

    frame_limit_count = 0
    game_over_count = 0

    print("========== MPC Agent v3.1 ==========")
    print(f"Horizon: {HORIZON}")
    print(f"Beam width: {BEAM_WIDTH}")
    print(f"Episodes: {EPISODES}")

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

    elapsed = time.perf_counter() - start_time

    print("\n========== FINAL RESULTS ==========")
    print(f"Average pipes: {sum(scores) / EPISODES:.2f}")
    print(f"Best pipes: {max(scores)}")
    print(f"Worst pipes: {min(scores)}")
    print(f"Average frames: {sum(frames_survived) / EPISODES:.2f}")
    print(f"Frame-limit episodes: {frame_limit_count}/{EPISODES}")
    print(f"Game-over episodes: {game_over_count}/{EPISODES}")
    print(f"Total time: {elapsed:.2f} seconds")

    env.close()


if __name__ == "__main__":
    main()
