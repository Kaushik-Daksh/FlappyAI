[![GitHub release](https://img.shields.io/github/v/release/Kaushik-Daksh/FlappyAI)](https://github.com/Kaushik-Daksh/FlappyAI/releases/latest)

# FlappyAI

An experimental AI project exploring different ways to teach an agent to
play Flappy Bird, from hand-designed controllers to predictive planning and
evolutionary learning.

The project uses the `FlappyBird-v0` environment from Gymnasium to develop,
test, and compare game-playing agents.

## Current Progress

The project has explored several approaches:

| Agent | Approach | Status |
|---|---|---|
| V1 — Algorithmic Agent | Position-based gap-centre controller | Baseline |
| V2 — Predictive Agent | Basic trajectory prediction | Failed experiment |
| V3 — MPC Agent | Beam-search-based predictive controller | Historical |
| V3.1 — MPC Agent | Safety margins and emergency behaviour | **Stable baseline** |
| V3.2 — MPC Agent | Early-alignment scoring | Failed experiment |
| V3.3 — MPC Agent | Bounded early-alignment scoring | Experimental; did not beat V3.1 |
| V4 — Reachability Agent | Expands and compares safe reachable states | Experimental; on hold |
| Neuroevolution | Neural network evolved through selection, crossover and mutation | In development |

### Current Best Results

V3.1 is the strongest stable controller based on the completed multi-seed
evaluations.

| Metric | V3 | V3.1 |
|---|---:|---:|
| Episodes surviving to frame limit across seeds 42–71 and 100–129 | 50/60 | 59/60 |
| Average pipes (seeds 42–71) | 157.33 | 158.00 |
| Average pipes (seeds 100–129) | 138.43 | 154.10 |

V4 also completed one 6000-frame test on seed 42, with a runtime of 124.65
seconds. This is a single-seed prototype result, not a multi-seed comparison
with V3.1.

For configurations, per-seed results, and failure analysis, see `docs/`.

## Project Structure

```text
FlappyAI/
├── agents/                     # Existing hand-designed and planning agents
│   ├── algorithmic_agent.py
│   ├── predictive_agent.py
│   ├── mpc_agent.py
│   ├── mpc_agent_v31.py
│   ├── mpc_agent_v32.py
│   ├── mpc_agent_v33.py
│   └── reachability_agent.py
├── neuroevolution/             # Neural network and evolutionary algorithm
│   ├── neural_network.py
│   ├── population.py
│   ├── evaluator.py
│   ├── README.md
│   └── tests/
├── evaluation/                 # Evaluations and diagnostics for existing agents
│   ├── diagnostics/
│   ├── evaluate.py
│   ├── evaluate_v31_h#_b#.py
│   ├── evaluate_v32.py
│   ├── inspect_flappy_observation.py
│   ├── run_mpc_v3.py
│   ├── run_mpc_v31.py
│   ├── test_reachability.py
│   ├── test_v33.py
│   ├── validate_mpc.py
│   └── watch_agent.py
├── tests/                      # Manual environment inspection utilities
├── docs/                       # Development log and experiment records
├── models/                     # Saved model checkpoints (when generated)
├── README.md
├── requirements.txt
└── .gitignore
```

The scripts in the root `tests/` directory are manual inspection and
simulation utilities, not automated pytest tests. Neuroevolution-specific
tests live alongside the neuroevolution implementation.

## Requirements

- Python 3.11
- Gymnasium
- flappy-bird-gymnasium
- NumPy
- Matplotlib
- PyTorch

The pinned dependency list is available in `requirements.txt`.

## Setup

Clone the repository:

```bash
git clone https://github.com/Kaushik-Daksh/FlappyAI.git
cd FlappyAI
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows Command Prompt:

```cmd
.venv\Scripts\activate
```

Git Bash:

```bash
source .venv/Scripts/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running Experiments

Run the MPC V3 evaluation:

```bash
python -m evaluation.run_mpc_v3
```

Run the MPC V3.1 evaluation:

```bash
python -m evaluation.run_mpc_v31
```

Run the reachability prototype test:

```bash
python -m evaluation.test_reachability
```

Watch the V3.1 agent play:

```bash
python -m evaluation.watch_agent
```

Run the multi-agent evaluation:

```bash
python -m evaluation.evaluate
```

Run all neuroevolution tests:

```bash
python -m neuroevolution.tests.run_all
```

## Neuroevolution Status

The current neuroevolution package contains:

- A feedforward neural network with 12 inputs, 8 hidden neurons, and 1 output.
- Population initialization and fitness storage.
- Tournament parent selection.
- Uniform crossover and Gaussian mutation.
- Elitism when creating the next generation.
- A Gymnasium evaluator that reuses one environment instance.

The current fitness function is:

```text
fitness = pipes_passed + frames_survived / max_frames
```

At this stage, individual evaluation and the evolutionary operations are
implemented and tested. The complete generation-training loop and multi-seed
fitness evaluation are still to be implemented.

See `neuroevolution/README.md` for the observation mapping and implementation
details.

## Roadmap

- [x] Explore the Flappy Bird environment and its physics.
- [x] Develop a basic algorithmic controller.
- [x] Experiment with predictive control.
- [x] Develop an MPC-style beam-search controller.
- [x] Improve controller safety and robustness.
- [x] Experiment with early-alignment scoring.
- [x] Prototype reachability-based control.
- [x] Build the initial neuroevolution network and population operations.
- [x] Implement individual fitness evaluation.
- [ ] Evaluate complete populations and evolve successive generations.
- [ ] Evaluate evolved agents across independent seeds.
- [ ] Compare evolutionary agents with the existing controllers.
- [ ] Explore reinforcement learning and visual perception as separate
      future directions.

## Contributions and Feedback

This is an ongoing learning project. Suggestions, feedback, bug reports, and
contributions are welcome.

If you find something interesting or have ideas for improving the agents,
feel free to open an issue or start a discussion.
