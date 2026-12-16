# Development Roadmap

This document outlines the planned development of FlappyAI.

## Current Position

MPC V3.1 is the strongest current implementation.

It reached the 6,000-frame evaluation limit in 59 out of 60 episodes across the two existing evaluation sets.

The next milestone is V3.2.

---

## V3.2 — Improved Predictive Control

**Primary goal:** Improve early alignment with upcoming pipe gaps and prevent failures caused by unreachable future gaps.

### 1. Investigate Planner Behaviour

Before changing the algorithm:

- Identify when valid candidate trajectories become unavailable.
- Record when emergency behaviour activates.
- Track bird position and velocity alongside upcoming pipe positions.
- Determine why the planner fails to prepare for seed 117's gap.

### 2. Early Gap Alignment

Introduce a way to evaluate alignment with upcoming gaps before horizontal overlap begins.

The controller should avoid waiting until a pipe is close before correcting its vertical position.

### 3. Reachability-Aware Planning

Evaluate whether the bird can realistically reach a future gap based on:

- Current vertical position.
- Current vertical velocity.
- Available actions.
- Time until the pipe arrives.
- Bird and pipe collision dimensions.

### 4. Improved Emergency Behaviour

Make emergency decisions account for upcoming obstacles and future reachability rather than relying only on the current bird position.

### 5. Evaluation

Compare V3.2 against V3 and V3.1.

Priority tests:

- Seed 117 — known V3.1 failure.
- Seeds 100–129 — independent validation set.
- Seeds 42–71 — original comparison set.
- Additional unseen seeds — generalization.

**Success criteria:**
- Resolve the known seed 117 failure.
- Preserve strong performance on previous seed sets.
- Avoid regressions on previously successful seeds.
- Improve consistency across unseen seeds.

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