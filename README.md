[![GitHub release](https://img.shields.io/github/v/release/Kaushik-Daksh/FlappyAI)](https://github.com/Kaushik-Daksh/FlappyAI/releases/latest)

# FlappyAI

An experimental AI project exploring algorithmic control and reinforcement learning to play Flappy Bird.

The project uses the `FlappyBird-v0` environment from Gymnasium to develop, test, and compare different approaches to game-playing AI.

## Current Progress

The project currently focuses on understanding the game environment, developing algorithmic agents, and evaluating their performance.

### Implemented Agents

| Agent | Description | Status |
|---|---|---|
| Algorithmic Agent V1 | Position-based gap-centre controller | Implemented |
| Predictive Agent V2 | Basic trajectory prediction | Experimental |
| MPC Agent V3 | Beam-search-based predictive controller | Implemented |
| MPC Agent V3.1 | Improved MPC controller with safety margins and emergency behaviour | Experimental |

### Current Best Results

MPC V3.1 was evaluated against V3 using two independent sets of 30 episodes.

| Metric | MPC V3 | MPC V3.1 |
|---|---:|---:|
| Episodes surviving to frame limit | 50/60 | 59/60 |
| Average pipes (seeds 42–71) | 157.33 | 158.00 |
| Average pipes (seeds 100–129) | 138.43 | 154.10 |

These results are from the current experimental setup and do not guarantee performance on every seed.

## Project Structure

```text
FlappyAI/
├── agents/
│   ├── algorithmic_agent.py
│   ├── predictive_agent.py
│   ├── mpc_agent.py
│   └── mpc_agent_v31.py
├── docs/
│   ├── DEVELOPMENT_LOG.md
│   ├── EXPERIMENTS.md
│   ├── FAILURE_ANALYSIS.md
│   └── ROADMAP.md
├── evaluation/
│   ├── diagnostics/
│   ├── evaluate.py
│   ├── run_mpc_v3.py
│   ├── run_mpc_v31.py
│   ├── validate_mpc.py
│   └── watch_agent.py
├── tests/
│   ├── inspect_collision_geometry.py
│   ├── inspect_game.py
│   └── simulate_physics.py
├── .gitignore
├── NOTE
├── README.md
└── requirements.txt
```

The scripts in `tests/` are manual inspection and simulation utilities. They are not automated pytest test cases.

`NOTE` preserves the original Algorithmic Agent V1 baseline results from the initial 10-episode evaluation.

## Requirements

- Python 3.11
- Gymnasium
- flappy-bird-gymnasium
- NumPy
- PyTorch

The complete dependency list is available in `requirements.txt`.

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

Watch the V3.1 agent play:

```bash
python -m evaluation.watch_agent
```

Run the multi-agent evaluation:

```bash
python -m evaluation.evaluate
```

## Roadmap

- [x] Explore the Flappy Bird environment and its physics.
- [x] Develop a basic algorithmic controller.
- [x] Experiment with predictive control.
- [x] Develop an MPC-style beam-search controller.
- [x] Improve controller safety and robustness.
- [ ] Investigate remaining MPC failure cases.
- [ ] Develop a Deep Q-Network (DQN) agent.
- [ ] Compare algorithmic and learning-based approaches.
- [ ] Explore visual perception and external game interaction.

## Contributions and Feedback

This is an ongoing learning project. Suggestions, feedback, bug reports, and contributions are welcome.

If you find something interesting or have ideas for improving the agents, feel free to open an issue or start a discussion.