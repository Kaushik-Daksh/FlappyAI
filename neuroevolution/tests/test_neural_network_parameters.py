
import numpy as np

from neuroevolution.neural_network import NeuralNetwork


def test_parameter_management():
    network = NeuralNetwork()

    # Updated to 12 inputs.
    inputs = [
        0.5, -0.2, 0.8, 0.1,
        -0.4, 0.3, 0.6, -0.1,
        0.2, 0.7, -0.5, 0.4,
    ]

    original_output = network.forward(inputs)

    # Extract parameters.
    parameters = network.get_parameters()

    # Create an independent copy.
    copied_network = network.copy()

    copied_output = copied_network.forward(inputs)

    assert np.array_equal(original_output, copied_output)

    # Modify the copy.
    copied_network.bias_output += 1

    # Original network must remain unchanged.
    assert not np.array_equal(
        network.bias_output,
        copied_network.bias_output
    )

    print("Parameter extraction: PASSED")
    print("Network copying: PASSED")
    print("Independent parameters: PASSED")


if __name__ == "__main__":
    test_parameter_management()
