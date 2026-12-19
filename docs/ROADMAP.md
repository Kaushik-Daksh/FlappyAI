# Development Roadmap

This document outlines the planned development of FlappyAI.

## Current Position

MPC V3.1 is the strongest current implementation.

With its established configuration (`horizon=30`, `beam_width=20`), it reached the 6,000-frame evaluation limit in 59 out of 60 episodes across the two established evaluation sets.

Additional parameter experiments on seeds 42–71 found that horizon 30 / beam width 20 outperformed the tested alternatives (30/100, 60/20, and 60/100). V3.1 remains the benchmark and will not be modified during V3.2 development.

The next milestone is V3.2.

---

## V3.2 — Improved Predictive Control

**Primary goal:** Improve early alignment with upcoming pipe gaps and prevent failures caused by poor preparation for future gaps.

V3.2 will be developed as a separate agent implementation so V3.1 remains available as a stable baseline.

### 1. First experiment: early alignment scoring

Change the trajectory-scoring function so that alignment with an approaching pipe gap begins to influence candidate ranking before horizontal overlap.

The first experiment should:

- Retain the existing flap penalty.
- Add a gradual alignment cost as a pipe approaches the bird.
- Preserve the existing physics simulation.
- Preserve the existing collision detection and safety margin.
- Preserve the beam-search structure.
- Preserve the existing emergency controller initially.

This isolates the effect of scoring changes.

### 2. Evaluate the scoring change

Compare V3.2 with V3.1 using identical configurations and seeds.

Priority tests:

- Seed 117 — known V3.1 failure.
- Seeds 42–71 — original comparison set.
- Seeds 100–129 — independent validation set.
- Additional unseen seeds — generalization.

Record average pipes, best and worst episode, average frames, frame-limit episodes, game-over episodes, and runtime.

Do not treat a single successful seed as evidence of a general improvement.

### 3. Reachability-aware planning

After evaluating the scoring change, investigate whether the planner should estimate if the bird can realistically reach a future gap based on:

- Current vertical position.
- Current vertical velocity.
- Available actions.
- Time until the pipe arrives.
- Bird and pipe collision dimensions.

Keep this as a separate change so its effect can be measured independently.

### 4. Pipe prediction limits

Investigate how the three pipe pairs in the current observation constrain longer-horizon planning.

Determine whether the planner needs a more explicit model of future pipe generation before extending its horizon.

Do not assume this is the cause of the poor horizon-60 results without further testing.

### 5. Improved emergency behaviour

Make emergency decisions account for upcoming obstacles and future reachability rather than relying only on immediate next-step evaluation.

This should be evaluated separately from the first V3.2 scoring experiment.

### 6. Success criteria

- Resolve or improve the known seed 117 failure.
- Preserve strong performance on previous seed sets.
- Avoid regressions on previously successful seeds.
- Improve consistency across unseen seeds.
- Keep computational cost reasonable.

---

## Future Versions

### DQN Agent

Develop a Deep Q-Network agent using the Gymnasium environment.

Explore:
- Neural-network-based action selection.
- Experience replay.
- Target networks.
- Reward design.
- Training stability and convergence.

Compare its performance with the algorithmic and MPC controllers.

### Visual Perception

Investigate replacing numerical environment observations with image-based inputs.

Explore whether an agent can identify the bird, pipes, and safe gaps directly from rendered frames.

### External Game Interaction

Explore controlling an external Flappy Bird implementation rather than relying exclusively on the Gymnasium environment.

---

## Development Principles

- Preserve earlier agent versions as baselines.
- Change one major algorithmic component at a time.
- Use reproducible seeds and consistent evaluation settings.
- Investigate failures instead of relying only on average scores.
- Validate improvements on unseen seeds.
- Document meaningful experiments and their results.
