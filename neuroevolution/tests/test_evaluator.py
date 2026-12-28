
from neuroevolution.neural_network import NeuralNetwork
from neuroevolution.evaluator import NeuroevolutionEvaluator


def test_evaluator():
    evaluator = NeuroevolutionEvaluator(max_frames=100)

    try:
        individual = NeuralNetwork()

        first_result = evaluator.evaluate_individual(
            individual,
            seed=42,
        )

        second_result = evaluator.evaluate_individual(
            individual,
            seed=43,
        )

        for result in (first_result, second_result):
            assert "fitness" in result
            assert "pipes_passed" in result
            assert "frames_survived" in result

            assert result["fitness"] >= 0
            assert result["pipes_passed"] >= 0
            assert 1 <= result["frames_survived"] <= 100

        print("Evaluator execution: PASSED")
        print("Environment reuse: PASSED")
        print("Fitness calculation: PASSED")
        print("Result structure: PASSED")

        print("\nEpisode 1:", first_result)
        print("Episode 2:", second_result)

    finally:
        evaluator.close()


if __name__ == "__main__":
    test_evaluator()
