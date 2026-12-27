[![GitHub
release](https://img.shields.io/github/v/release/Kaushik-Daksh/FlappyAI)](https://github.com/Kaushik-Daksh/FlappyAI/releases/latest)

# FlappyAI

An experimental AI project exploring different ways to teach an agent to
play Flappy Bird, from hand-designed controllers to predictive planning
and evolutionary learning.

The project uses the `FlappyBird-v0` environment from Gymnasium to
develop, test, and compare game-playing agents.

## Current Progress

The project has explored several approaches:

  -----------------------------------------------------------------------
  Agent                   Approach                Status
  ----------------------- ----------------------- -----------------------
  V1 --- Algorithmic      Position-based          Baseline
  Agent                   gap-centre controller   

  V2 --- Predictive Agent Basic trajectory        Failed experiment
                          prediction              

  V3 --- MPC Agent        Beam-search-based       Historical
                          predictive controller   

  V3.1 --- MPC Agent      Safety margins and      **Stable baseline**
                          emergency behaviour     

  V3.2 --- MPC Agent      Early-alignment scoring Failed experiment

  V3.3 --- MPC Agent      Bounded early-alignment Experimental; did not
                          scoring                 beat V3.1

  V4 --- Reachability     Expands and compares    Experimental; on hold
  Agent                   safe reachable states   
  -----------------------------------------------------------------------

### Current Best Results

V3.1 is the strongest stable controller based on the completed
multi-seed evaluations.

  ---------------------------------------------------------------------
  Metric                                    V3                     V3.1
  ------------------- ------------------------ ------------------------
  Episodes surviving                     50/60                    59/60
  to frame limit                               
  across seeds 42--71                          
  and 100--129                                 

  Average pipes                         157.33                   158.00
  (seeds 42--71)                               

  Average pipes                         138.43                   154.10
  (seeds 100--129)                             
  ---------------------------------------------------------------------

V4 also completed one 6000-frame test on seed 42, with a runtime of
124.65 seconds. This is a single-seed prototype result, not a multi-seed
comparison with V3.1.

For full configurations, per-seed results, and failure analysis, see the
documentation in `docs/`.

## Project Structure

``` text
FlappyAI/
├── agents/
│   ├── algorithmic_agent.py
│   ├── predictive_agent.py
│   ├── mpc_agent.py
│   ├── mpc_agent_v31.py
│   ├── mpc_agent_v32.py
│   ├── mpc_agent_v33.py
│   └── reachability_agent.py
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
│   ├── evaluate_v32.py
│   ├── test_reachability.py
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

The scripts in `tests/` are manual inspection and simulation utilities.
They are not automated pytest test cases.

`NOTE` preserves the original Algorithmic Agent V1 baseline results from
the initial 10-episode evaluation.

## Requirements

-   Python 3.11
-   Gymnasium
-   flappy-bird-gymnasium
-   NumPy
-   PyTorch

The complete dependency list is available in `requirements.txt`.

## Setup

Clone the repository:

``` bash
git clone https://github.com/Kaushik-Daksh/FlappyAI.git
cd FlappyAI
```

Create and activate a virtual environment:

``` bash
python -m venv .venv
```

Windows Command Prompt:

``` cmd
.venv\Scripts\activate
```

Git Bash:

``` bash
source .venv/Scripts/activate
```

Install dependencies:

``` bash
pip install -r requirements.txt
```

## Running Experiments

Run the MPC V3 evaluation:

``` bash
python -m evaluation.run_mpc_v3
```

Run the MPC V3.1 evaluation:

``` bash
python -m evaluation.run_mpc_v31
```

Run the reachability prototype test:

``` bash
python -m evaluation.test_reachability
```

Watch the V3.1 agent play:

``` bash
python -m evaluation.watch_agent
```

Run the multi-agent evaluation:

``` bash
python -m evaluation.evaluate
```

## Roadmap

-   [x] Explore the Flappy Bird environment and its physics.
-   [x] Develop a basic algorithmic controller.
-   [x] Experiment with predictive control.
-   [x] Develop an MPC-style beam-search controller.
-   [x] Improve controller safety and robustness.
-   [x] Experiment with early-alignment scoring.
-   [x] Prototype reachability-based control.
-   [ ] Build a neural network controlled by an evolutionary algorithm.
-   [ ] Implement fitness evaluation, parent selection, crossover, and
    mutation.
-   [ ] Evaluate evolved agents across independent seeds.
-   [ ] Compare evolutionary agents with the existing controllers.
-   [ ] Explore reinforcement learning and visual perception as separate
    future directions.

## Contributions and Feedback

This is an ongoing learning project. Suggestions, feedback, bug reports,
and contributions are welcome.

If you find something interesting or have ideas for improving the
agents, feel free to open an issue or start a discussion.
