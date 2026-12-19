# Development Log

This document summarizes the major development milestones of FlappyAI.

## V1 — Algorithmic Agent

Created a basic position-based controller that compares the bird's vertical position with the centre of the current pipe gap.

**Outcome:** Established a baseline but struggled with longer-term survival because it did not account for future pipe positions or sufficiently consider vertical velocity.

## V2 — Predictive Agent

Introduced basic trajectory prediction to estimate the bird's future vertical movement.

**Outcome:** Failed consistently because it did not correctly account for when future pipes would arrive or how the bird would interact with them.

## V3 — Model Predictive Control

Introduced beam-search-based planning to evaluate possible sequences of flap and no-flap actions.

**Outcome:** Major improvement in survival and pipe-passing performance. However, independent evaluation exposed several failure cases.

## V3.1 — Improved MPC

Added safety margins and emergency behaviour to improve the reliability of V3.

**Outcome:** Reached the 6,000-frame evaluation limit in 59 of 60 episodes across the two established evaluation sets (seeds 42–71 and 100–129).

### Additional V3.1 parameter experiments

The original V3.1 configuration (`horizon=30`, `beam_width=20`) was compared against three alternative configurations on seeds 42–71:

| Horizon | Beam width | Average pipes | Frame-limit episodes | Game-over episodes | Runtime |
|---:|---:|---:|---:|---:|---:|
| 30 | 20 | 158.00 | 30/30 | 0/30 | 225.59 s |
| 30 | 100 | 150.80 | 27/30 | 3/30 | 1,510.48 s |
| 60 | 20 | 113.37 | 13/30 | 17/30 | 354.25 s |
| 60 | 100 | 102.70 | 14/30 | 16/30 | 1,439.43 s |

**Finding:** The original 30/20 configuration was strongest and fastest among these four tested configurations. Increasing the horizon or beam width did not improve this benchmark. These results do not establish why the alternatives performed worse; they establish the measured performance difference under this evaluation setup.

## Current Development — V3.2

V3.2 is a separate experimental implementation. V3.1 remains unchanged as the comparison baseline.

The first V3.2 experiment changes trajectory scoring only: it adds a gradual alignment cost for approaching pipe gaps before horizontal overlap begins. Physics simulation, collision detection, beam-search structure, and emergency behaviour are intended to remain the same as V3.1.

Later investigations may address pipe prediction limits and emergency behaviour, but those components are not part of the first scoring experiment.

For detailed evaluation data, see [EXPERIMENTS.md](EXPERIMENTS.md).

For diagnosed failures, see [FAILURE_ANALYSIS.md](FAILURE_ANALYSIS.md).

For planned improvements, see [ROADMAP.md](ROADMAP.md).
