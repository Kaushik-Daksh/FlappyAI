
# Failure Analysis

This document records observed failure modes and separates direct observations from possible explanations.

## V2 — Incorrect Future-Pipe Timing

### Observation

In a 30-episode evaluation over seeds 42–71, V2 failed at frame 50 in every episode and passed no pipes.

### Analysis

The controller's prediction did not adequately account for when a future pipe would reach the bird's horizontal position.

It effectively continued reasoning about the currently relevant gap instead of switching targets according to predicted pipe motion.

This is the primary identified design weakness of V2.

## V3 — Variability Across Seed Sets

### Observation

V3 performed strongly on seeds 42–71:
- Average pipes: 157.33
- Game overs: 1/30

However, on seeds 100–129:
- Average pipes: 138.43
- Game overs: 9/30

### Analysis

The first seed set alone gave an overly optimistic view of robustness. The second set demonstrated that V3 could still fail under different environment seeds.

The data establishes seed sensitivity, but it does not by itself identify a single cause.

## V3.1 — Seed 117 Collision Investigation

### Initial Failure

A V3.1 diagnostic run on seed 117, horizon 30, beam width 20, reached:
- Frame: 1591
- Score: 41
- Bird X: approximately 57
- Bird Y at collision: approximately 160
- Bird vertical velocity immediately before collision: 7

The relevant pipe pair was approximately:
- Pipe X: 89.6 px at the reported collision state
- Upper-pipe lower edge: 170 px
- Lower-pipe upper edge: 270 px

The bird's vertical rectangle was approximately Y=160 to Y=184, so it overlapped the upper pipe boundary by approximately 10 px while horizontally intersecting the pipe.

The final recorded frames showed the bird descending:

| Frame | Bird Y | Velocity | Action |
|---:|---:|---:|---:|
| 1589 | 139 | 5 | 0 |
| 1590 | 145 | 6 | 0 |
| 1591 | 152 | 7 | 0 |

Following the environment step, the bird reached Y=160 and collided.

### Horizon and Beam Investigation

Increasing beam width from 20 to 100 at horizon 30 did not resolve seed 117.

A horizon 45 / beam 100 run survived to frame 2243 (score 58), then failed at another pipe boundary. Diagnostics showed beam-empty events and fallback actions.

A horizon 60 / beam 100 run reached the 6000-frame limit for seed 117, but its diagnostic output still showed beam-empty events and fallback use.

This single-seed result did not establish that the configuration was generally better.

### Interpretation

The diagnostics show that the bird collided with the upper pipe while descending and that the controller sometimes had to rely on fallback behaviour.

They do not establish that increasing the horizon or beam width is a reliable fix. The 30-episode sweep showed that both changes reduced aggregate performance.

## V3.1 — Parameter Sweep Regressions

### Observations

On seeds 42–71:

| Horizon | Beam Width | Average Pipes | Frame Limit | Game Over |
|---:|---:|---:|---:|---:|
| 30 | 20 | 158.00 | 30/30 | 0/30 |
| 30 | 100 | 150.80 | 27/30 | 3/30 |
| 60 | 20 | 113.37 | 13/30 | 17/30 |
| 60 | 100 | 102.70 | 14/30 | 16/30 |

### Hypotheses (Not Proven)

Potential explanations include:

1. The scoring function may not rank candidates better simply because more candidates are retained.
2. A longer horizon may extend beyond the useful pipe information represented in the current observation, making later simulated decisions less reliable.
3. More search may increase computation without improving the quality of the chosen first action.
4. Longer candidate rollouts may accumulate scoring effects that do not correspond well to actual survival.

These are hypotheses to guide future experiments, not conclusions demonstrated by the parameter sweep.

## V3.2 — Early-Alignment Scoring Regression

### Observation

V3.2 added an alignment cost to candidate scoring while retaining the V3.1 physics and collision model.

The cost was accumulated during simulated future frames.

It applied:
- A full alignment cost when a pipe overlapped the bird horizontally.
- A distance-weighted cost for an approaching pipe within 120 px.
- A default alignment weight of 0.5.

On seeds 42–71, V3.2 achieved:

| Metric | V3.1 | V3.2 |
|---|---:|---:|
| Average pipes | 158.00 | 62.93 |
| Worst | 158 | 4 |
| Average frames | 6000.00 | 2418.30 |
| Frame-limit episodes | 30/30 | 3/30 |
| Game-over episodes | 0/30 | 27/30 |
| Runtime | 225.59 s | 289.65 s |

### Possible Causes

The following are implementation-based hypotheses, not yet isolated by ablation tests.

#### 1. Repeated Accumulation

The same pipe can contribute alignment cost on many simulated frames.

This may make the alignment term dominate other scoring terms.

#### 2. Competing Targets

More than one pipe may contribute to the cost during a rollout.

Their preferred gap centres may not be simultaneously achievable.

#### 3. Weight Scale

The alignment weight of 0.5 may be too large relative to the existing flap penalty and other score terms.

#### 4. Lookahead Shaping

The linear distance weighting may encourage premature or excessive alignment before the next pipe is the immediate control target.

The aggregate results demonstrate that the V3.2 scoring design is unsuccessful in its current form. They do not prove which of these factors caused the regression.

### Decision

Do not replace V3.1 with V3.2.

Preserve V3.2 as a failed experiment and keep its implementation available for future comparison.

## General Experimental Lessons

- Evaluate on identical seed sets when comparing parameter changes.
- Use a second independent seed set before claiming broad robustness.
- Change one conceptual part at a time.
- Preserve known-good versions.
- Treat diagnostic traces as evidence about individual failures, not proof of population-wide performance.
- Distinguish measured results from hypotheses about why those results occurred.
