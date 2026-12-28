# Development Log

## Project Overview

FlappyAI is an experimental project exploring agents that play the
Gymnasium Flappy Bird environment. Development has progressed from a
simple position-based controller to predictive control and
model-predictive control (MPC).

The current objective is to improve reliable survival while keeping
experiments reproducible and preserving earlier implementations for
comparison.

## Environment and Setup

-   Environment: `FlappyBird-v0` from `flappy-bird-gymnasium`
-   Observation mode: `use_lidar=False`
-   Action `0`: Do not flap
-   Action `1`: Flap
-   Screen dimensions: 288 × 512
-   Bird horizontal position: approximately 57 px
-   Bird dimensions: approximately 34 × 24 px
-   Pipe dimensions: approximately 52 × 320 px
-   Pipe gap: approximately 100 px
-   Pipe horizontal speed: approximately −4 px/frame
-   Gravity: 1
-   Flap velocity: −9
-   Maximum downward velocity: 10
-   Ground Y coordinate: approximately 404.48 px

The 12-value observation contains three pipe records (x, upper-pipe
lower edge, lower-pipe upper edge), followed by bird Y position,
vertical velocity, and rotation.

The environment's documented rewards are approximately: - +0.1 per alive
frame - +1.0 for passing a pipe - −1.0 on death

## Agent Versions

### V1 --- Algorithmic Position Controller

File: `agents/algorithmic_agent.py`

V1 uses the current gap centre and the bird's vertical position to
decide when to flap. It is a simple baseline and does not explicitly
simulate future motion.

Initial 10-episode evaluation: - Average pipes: 7.2 - Best: 16 - Worst:
2 - Average frames: 319.7

Later 30-episode evaluation over seeds 42--71: - Average pipes: 3.73 -
Best: 13 - Worst: 1 - Average frames: 189.43

The different results demonstrate why evaluation seed sets and run
settings must be recorded alongside metrics.

### V2 --- Predictive Controller

File: `agents/predictive_agent.py`

V2 introduced basic trajectory prediction.

In a 30-episode evaluation over seeds 42--71: - All 30 episodes failed
at frame 50. - Average pipes: 0.

The main identified weakness was that the controller did not adequately
account for the time at which future pipes would reach the bird. It
treated the currently relevant gap as if it remained the relevant target
throughout the prediction horizon.

V2 is retained as a failed experiment for historical comparison.

### V3 --- Model-Predictive Control with Beam Search

File: `agents/mpc_agent.py`

V3 simulates candidate action sequences and uses beam search to retain
promising candidates. It also includes fallback behaviour when the beam
cannot provide a usable candidate.

Evaluation over seeds 42--71: - Average pipes: 157.33 - Best: 158 -
Worst: 138 - Average frames: 5974.1 - Frame-limit episodes: 29/30 -
Game-over episodes: 1/30 - Runtime: 222.44 s

Independent evaluation over seeds 100--129: - Average pipes: 138.43 -
Best: 158 - Worst: 13 - Average frames: 5263.90 - Frame-limit episodes:
21/30 - Game-over episodes: 9/30 - Runtime: 1213.54 s

The independent seed set exposed substantial variability that was not
visible in the first evaluation.

### V3.1 --- Safety-Margin and Emergency-Action Improvements

File: `agents/mpc_agent_v31.py`

V3.1 added a safety margin and emergency-action behaviour while
retaining the MPC structure. It became the strongest stable controller
in the evaluated versions.

Evaluation over seeds 42--71: - Average pipes: 158.00 - Best: 158 -
Worst: 158 - Average frames: 6000.00 - Frame-limit episodes: 30/30 -
Game-over episodes: 0/30 - Runtime: 225.59 s

Independent evaluation over seeds 100--129: - Average pipes: 154.10 -
Best: 158 - Worst: 41 - Average frames: 5853.03 - Frame-limit episodes:
29/30 - Game-over episodes: 1/30 - Runtime: 213.51 s

Across the combined 60 episodes, V3 survived 50/60 episodes to the frame
limit, while V3.1 survived 59/60.

V3.1 is retained as the current stable baseline.

#### V3.1 Horizon and Beam-Width Experiments

All configurations below were evaluated over the same 30 seeds, 42--71,
with a 6000-frame episode limit.

  -------------------------------------------------------------------------------
    Horizon    Beam   Average    Best   Worst   Average   Frame    Game   Runtime
              Width     Pipes                    Frames   Limit    Over 
  --------- ------- --------- ------- ------- --------- ------- ------- ---------
         30      20    158.00     158     158   6000.00   30/30    0/30  225.59 s

         30     100    150.80     158      62   5728.60   27/30    3/30 1510.48 s

         60      20    113.37     158       2   4323.60   13/30   17/30  354.25 s

         60     100    102.70     158       9   3920.50   14/30   16/30 1439.43 s
  -------------------------------------------------------------------------------

Within these tested configurations, horizon 30 and beam width 20
performed best and were also the fastest.

Increasing beam width to 100 or horizon to 60 did not improve results.

These are empirical observations for this seed set, not proof that the
same configuration is optimal for every possible seed or environment
setting.

### V3.2 --- Early-Alignment Scoring Experiment

Files: - `agents/mpc_agent_v32.py` - `evaluation/evaluate_v32.py`

V3.2 was created as a controlled scoring experiment based on V3.1.

The intended scope was to change candidate ranking while keeping the
following aligned with V3.1: - Physics simulation - Collision
detection - Beam-search structure - Emergency-action behaviour -
Fallback behaviour

The new scoring term attempted to encourage the bird to align with an
upcoming pipe gap before horizontal overlap.

The implementation: - Predicted pipe horizontal position using the
existing pipe speed. - Applied an alignment cost when a pipe overlapped
the bird horizontally. - Applied a distance-weighted alignment cost to
an approaching pipe within a 120 px lookahead. - Used
`alignment_weight=0.5`. - Used `alignment_distance=120`. - Added the
alignment cost during simulated future frames.

Syntax compilation and import/constructor checks passed before
evaluation.

#### V3.2 Evaluation

V3.2 was evaluated over seeds 42--71, with: - Episodes: 30 - Horizon:
30 - Beam width: 20 - Maximum frames per episode: 6000

Results: - Average pipes: 62.93 - Best: 158 - Worst: 4 - Average frames:
2418.30 - Frame-limit episodes: 3/30 - Game-over episodes: 27/30 -
Runtime: 289.65 s

V3.2 was a substantial regression compared with V3.1 on this seed set.

The early-alignment scoring change should not replace V3.1.

The detailed episode results and analysis are recorded in
`EXPERIMENTS.md` and `FAILURE_ANALYSIS.md`.

### V3.3 --- Conservative Early-Alignment Experiment

File: `agents/mpc_agent_v33.py`

V3.3 returned to the V3.1 controller and tested a bounded
early-alignment cost for only the nearest upcoming pipe. The aim was to
avoid the repeated, potentially dominant cost accumulation used by V3.2.

The implementation kept V3.1's core physics, collision checks,
beam-search structure, emergency behaviour, and fallback behaviour. It
introduced a bounded early cost with a maximum contribution of 2.0.

The 30-episode evaluation used seeds 42--71, horizon 30, and beam width
20. Three alignment weights were tested:

  -----------------------------------------------------------------------------
    Alignment   Average     Best    Worst   Average    Frame     Game   Runtime
       weight     pipes                      frames    limit     over 
  ----------- --------- -------- -------- --------- -------- -------- ---------
          0.1    153.07      158       10   5814.17    29/30     1/30  337.47 s

         0.05    155.67      158       88   5912.10    29/30     1/30  645.98 s

        0.025    146.17      158       26   5553.93    24/30     6/30  713.56 s
  -----------------------------------------------------------------------------

Lowering the weight did not consistently improve performance. V3.3 did
not outperform V3.1 on this seed set and remains an experimental branch
of the project rather than the stable baseline.

### V4 --- Reachability-Based Controller

File: `agents/reachability_agent.py`

V4 explored a different planning approach. Instead of scoring complete
candidate trajectories with MPC beam search, it expanded possible bird
states under flap and no-flap actions, discarded states that collided,
and compared the remaining safe reachable states.

A state tracks both vertical position and vertical velocity. The
implementation uses rounded position and velocity values to deduplicate
states, so its reachable-state representation is approximate.

The initial evaluation script is `evaluation/test_reachability.py`. On
seed 42, V4: - Survived 6000 frames. - Received a total reward of
742.20. - Did not terminate or truncate before the imposed test limit. -
Took 124.65 seconds overall. - Averaged 20.760 ms per action decision.

This is a single-seed result only. It is not directly comparable to
V3.1's 30-episode aggregate result, and V4 has not been validated across
a multi-seed evaluation. Its runtime was also substantially higher than
V3.1's average runtime per episode.

V4 is intentionally on hold. Its implementation is preserved for future
study and optimization.

## Current Status

-   V3.1 remains the strongest stable controller based on the completed
    multi-seed evaluations.
-   V3.2 and V3.3 are preserved scoring experiments that regressed
    against V3.1.
-   V4 is a reachability-based prototype with one successful 6000-frame
    seed 42 test; broader evaluation and performance optimization are
    pending.
-   The next planned development track is a from-scratch neuroevolution
    agent using populations, fitness-based selection,
    crossover/breeding, and mutation.


### Neuroevolution — Initial Implementation and Package Organization

The first neuroevolution components have been implemented separately from
the existing hand-designed and planning agents.

The `neuroevolution/` package now contains:

- `neural_network.py`: a 12-8-1 feedforward neural network with sigmoid
  activation and a binary flap/no-flap action mapping.
- `population.py`: population initialization, fitness storage, tournament
  selection, uniform crossover, Gaussian mutation, and elitism.
- `evaluator.py`: single-individual evaluation in `FlappyBird-v0`, with
  one reusable environment instance.
- `tests/`: focused tests for the network, population operations, and
  environment evaluator.

The environment observation mapping was inspected in
`flappy_bird_gymnasium/envs/flappy_bird_env.py`. The network receives all
12 normalized features: three sorted pipe records (horizontal position,
top boundary, and bottom boundary for each), followed by bird vertical
position, vertical velocity, and rotation.

The current fitness function is:

`fitness = pipes_passed + frames_survived / max_frames`

The network, parameter-management, population, crossover, mutation, and
evolution tests pass. The individual evaluator was also tested against the
real environment. Evaluating a complete population and running successive
generations remain the next implementation steps.

Neuroevolution code and tests are kept in their own package so the existing
V1–V4 agents and their evaluation scripts remain separate and available.
