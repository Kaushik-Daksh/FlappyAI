# Experiment Results

This document records the evaluation configurations and measured performance of FlappyAI agents.

## Evaluation Environment

- Environment: `FlappyBird-v0`
- Observation: 12 numerical features
- Actions: 0 (no flap), 1 (flap)
- Maximum evaluation length: 6,000 frames

## Algorithmic Agent V1

Initial evaluation:

| Metric | Result |
|---|---:|
| Episodes | 10 |
| Average pipes | 7.2 |
| Best episode | 16 |
| Worst episode | 2 |
| Average frames | 319.7 |

Later evaluation, seeds 42–71:

| Metric | Result |
|---|---:|
| Episodes | 30 |
| Average pipes | 3.73 |
| Best episode | 13 |
| Worst episode | 1 |
| Average frames | 189.43 |

## Predictive Agent V2

Evaluation, seeds 42–71:

| Metric | Result |
|---|---:|
| Episodes | 30 |
| Average pipes | 0 |
| Episodes failing at frame 50 | 30 |

The controller failed consistently due to shortcomings in its prediction of future pipe interactions.

## MPC Agent V3

Configuration:
- Horizon: 60 by default in the multi-episode evaluation.
- Beam width: 60 by default in the multi-episode evaluation.
- Maximum frames: 6,000.

Initial standalone experiment:

| Metric | Result |
|---|---:|
| Seed | 42 |
| Horizon | 30 |
| Beam width | 20 |
| Frames survived | 6,000 |
| Pipes passed | 158 |

Evaluation, seeds 42–71:

| Metric | Result |
|---|---:|
| Episodes | 30 |
| Average pipes | 157.33 |
| Best episode | 158 |
| Worst episode | 138 |
| Frame-limit survival | 29/30 |
| Runtime | 222.44 seconds |

Independent validation, seeds 100–129:

| Metric | Result |
|---|---:|
| Episodes | 30 |
| Average pipes | 138.43 |
| Best episode | 158 |
| Worst episode | 13 |
| Frame-limit survival | 21/30 |
| Runtime | 1,213.54 seconds |

## MPC Agent V3.1

### Established baseline: horizon 30, beam width 20

Evaluation, seeds 42–71:

| Metric | Result |
|---|---:|
| Episodes | 30 |
| Average pipes | 158 |
| Best episode | 158 |
| Worst episode | 158 |
| Frame-limit survival | 30/30 |
| Runtime | 225.59 seconds |

Independent validation, seeds 100–129:

| Metric | Result |
|---|---:|
| Episodes | 30 |
| Average pipes | 154.10 |
| Best episode | 158 |
| Worst episode | 41 |
| Frame-limit survival | 29/30 |
| Runtime | 213.51 seconds |

### Parameter comparison: seeds 42–71

The following experiments used the same 30-episode seed set and a 6,000-frame episode limit.

| Horizon | Beam width | Average pipes | Best | Worst | Average frames | Frame-limit episodes | Game-over episodes | Runtime |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 30 | 20 | 158.00 | 158 | 158 | 6,000.00 | 30/30 | 0/30 | 225.59 s |
| 30 | 100 | 150.80 | 158 | 62 | 5,728.60 | 27/30 | 3/30 | 1,510.48 s |
| 60 | 20 | 113.37 | 158 | 2 | 4,323.60 | 13/30 | 17/30 | 354.25 s |
| 60 | 100 | 102.70 | 158 | 9 | 3,920.50 | 14/30 | 16/30 | 1,439.43 s |

**Observations:**

- Horizon 30 / beam width 20 was the strongest configuration in this comparison: all 30 episodes reached the frame limit.
- At horizon 30, increasing beam width to 100 reduced frame-limit survival from 30/30 to 27/30 and increased runtime substantially.
- At beam width 20, increasing the horizon to 60 reduced frame-limit survival to 13/30.
- Horizon 60 / beam width 100 reached the frame limit in 14/30 episodes and had the lowest average pipe count of the four configurations.
- Larger beam width increased runtime substantially in these tests.

These are empirical observations, not a confirmed explanation of the underlying causes. The experiments changed one parameter at a time for the 30/20 versus 30/100 and 30/20 versus 60/20 comparisons. The 60/100 result tests the combined change.

## V3 vs V3.1

Combined results across both 30-episode seed sets:

| Metric | V3 | V3.1 |
|---|---:|---:|
| Episodes reaching frame limit | 50/60 | 59/60 |

| Seed range | V3 average pipes | V3.1 average pipes |
|---|---:|---:|
| 42–71 | 157.33 | 158.00 |
| 100–129 | 138.43 | 154.10 |

## V3.2

V3.2 is under development. Its first planned experiment changes the trajectory-scoring function while keeping the V3.1 physics simulation, collision detection, beam-search structure, and emergency controller unchanged.

No V3.2 performance results are recorded yet.

## Notes

- All results use the current experimental environment and evaluation setup.
- Frame-limit survival means reaching 6,000 frames, not indefinite survival.
- Results should be compared using identical seeds and configurations.
- Runtime can vary with system load and should not be treated as a fixed performance guarantee.
- V3 and V3.1 remain preserved as comparison baselines.
