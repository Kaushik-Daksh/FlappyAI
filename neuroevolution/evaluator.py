
import gymnasium as gym
import flappy_bird_gymnasium


class NeuroevolutionEvaluator:
    def __init__(self, max_frames=6000):
        self.max_frames = max_frames

        self.env = gym.make(
            "FlappyBird-v0",
            use_lidar=False,
        )

    def evaluate_individual(self, individual, seed=42):
        observation, info = self.env.reset(seed=seed)

        pipes_passed = 0
        frames_survived = 0

        while frames_survived < self.max_frames:
            action = individual.choose_action(observation)

            observation, reward, terminated, truncated, info = (
                self.env.step(action)
            )

            frames_survived += 1

            if reward == 1.0:
                pipes_passed += 1

            if terminated or truncated:
                break

        fitness = pipes_passed + (
            frames_survived / self.max_frames
        )

        return {
            "fitness": fitness,
            "pipes_passed": pipes_passed,
            "frames_survived": frames_survived,
        }

    def close(self):
        self.env.close()
