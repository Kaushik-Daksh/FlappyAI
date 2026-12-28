# Neuroevolution

This package contains the neural-network and evolutionary components used to
teach an agent to play `FlappyBird-v0`.

## Current architecture

- `neural_network.py`: 12-input, 8-hidden-neuron, 1-output feedforward network.
- `population.py`: population initialization, fitness storage, tournament
  selection, uniform parameter crossover, mutation, and elitism.
- `evaluator.py`: evaluates one individual in the real Gymnasium environment
  and reuses a single environment instance across evaluations.
- `tests/`: focused tests for the network, evolutionary operations, and
  environment evaluator.

## Observation inputs

The environment returns 12 normalized values:

| Index | Meaning |
|---:|---|
| 0 | Horizontal position of the first pipe in the sorted pipe list |
| 1 | Top boundary of the first pipe gap |
| 2 | Bottom boundary of the first pipe gap |
| 3 | Horizontal position of the second pipe |
| 4 | Top boundary of the second pipe gap |
| 5 | Bottom boundary of the second pipe gap |
| 6 | Horizontal position of the third pipe |
| 7 | Top boundary of the third pipe gap |
| 8 | Bottom boundary of the third pipe gap |
| 9 | Bird vertical position |
| 10 | Bird vertical velocity |
| 11 | Bird rotation |

The horizontal pipe positions are normalized by screen width (288 px).
Vertical pipe positions and bird position are normalized by screen height
(512 px). Bird velocity is normalized by the environment's maximum vertical
velocity, and rotation is normalized by 90 degrees.

## Fitness

The current evaluator uses:

```text
fitness = pipes_passed + frames_survived / max_frames
```

Pipe progression is the primary score. Survival time contributes a fractional
tie-breaker between 0 and 1.

The current evaluator evaluates one episode per individual. Multi-seed
evaluation and a complete generation-training loop have not yet been added.

## Running tests

From the repository root, with the project virtual environment activated:

```bash
python -m neuroevolution.tests.run_all
```

The evaluator test requires the dependencies in the root `requirements.txt`.
