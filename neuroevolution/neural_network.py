
import numpy as np


class NeuralNetwork:
    def __init__(self, input_size=12, hidden_size=8, output_size=1):
        self.input_size = input_size
        self.hidden_size = hidden_size
        self.output_size = output_size

        self.weights_input_hidden = np.random.randn(
            hidden_size, input_size
        )

        self.bias_hidden = np.random.randn(hidden_size)

        self.weights_hidden_output = np.random.randn(
            output_size, hidden_size
        )

        self.bias_output = np.random.randn(output_size)

    @staticmethod
    def sigmoid(x):
        return 1 / (1 + np.exp(-np.clip(x, -500, 500)))

    def forward(self, inputs):
        inputs = np.asarray(inputs, dtype=float)

        if inputs.shape != (self.input_size,):
            raise ValueError(
                f"Expected {self.input_size} inputs, "
                f"got shape {inputs.shape}"
            )

        if not np.all(np.isfinite(inputs)):
            raise ValueError("Inputs must contain finite values.")

        hidden_input = (
            np.dot(self.weights_input_hidden, inputs)
            + self.bias_hidden
        )

        hidden_output = self.sigmoid(hidden_input)

        output_input = (
            np.dot(self.weights_hidden_output, hidden_output)
            + self.bias_output
        )

        return self.sigmoid(output_input)

    def decide(self, inputs):
        output = self.forward(inputs)
        return int(output[0] >= 0.5)

    def choose_action(self, observation):
        """Interface compatible with existing FlappyAI agents."""
        return self.decide(observation)

    def get_parameters(self):
        return {
            "weights_input_hidden": self.weights_input_hidden.copy(),
            "bias_hidden": self.bias_hidden.copy(),
            "weights_hidden_output": self.weights_hidden_output.copy(),
            "bias_output": self.bias_output.copy(),
        }

    def set_parameters(self, parameters):
        expected_shapes = {
            "weights_input_hidden": (
                self.hidden_size, self.input_size
            ),
            "bias_hidden": (self.hidden_size,),
            "weights_hidden_output": (
                self.output_size, self.hidden_size
            ),
            "bias_output": (self.output_size,),
        }

        for name, shape in expected_shapes.items():
            if name not in parameters:
                raise ValueError(f"Missing parameter: {name}")

            value = np.asarray(parameters[name], dtype=float)

            if value.shape != shape:
                raise ValueError(
                    f"{name} must have shape {shape}, "
                    f"got {value.shape}"
                )

            if not np.all(np.isfinite(value)):
                raise ValueError(
                    f"{name} contains non-finite values"
                )

        self.weights_input_hidden = np.asarray(
            parameters["weights_input_hidden"], dtype=float
        ).copy()

        self.bias_hidden = np.asarray(
            parameters["bias_hidden"], dtype=float
        ).copy()

        self.weights_hidden_output = np.asarray(
            parameters["weights_hidden_output"], dtype=float
        ).copy()

        self.bias_output = np.asarray(
            parameters["bias_output"], dtype=float
        ).copy()

    def copy(self):
        new_network = NeuralNetwork(
            self.input_size,
            self.hidden_size,
            self.output_size,
        )

        new_network.set_parameters(self.get_parameters())

        return new_network
