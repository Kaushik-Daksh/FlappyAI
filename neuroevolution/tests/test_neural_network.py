
from neuroevolution.neural_network import NeuralNetwork


def test_neural_network():
    network = NeuralNetwork()

    # Simulated 12-feature environment observation.
    observation = [
        0.5, -0.2, 0.8, 0.1,
        -0.4, 0.3, 0.6, -0.1,
        0.2, 0.7, -0.5, 0.4,
    ]

    output = network.forward(observation)
    action = network.choose_action(observation)

    assert output.shape == (1,)
    assert 0 <= output[0] <= 1
    assert action in (0, 1)

    print("Input size: PASSED")
    print("Forward propagation: PASSED")
    print("Action selection: PASSED")

    print("\nNetwork output:", output)
    print("Selected action:", action)


if __name__ == "__main__":
    test_neural_network()
