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

**Outcome:** Reached the 6,000-frame evaluation limit in 59 of 60 episodes across two evaluation sets.

## Current Development — V3.2

The next version will focus on early alignment with upcoming pipe gaps, reachability-aware planning, and improved emergency behaviour.

The known seed 117 failure will be the initial investigation target.

For detailed evaluation data, see [EXPERIMENTS.md](EXPERIMENTS.md).

For diagnosed failures, see [FAILURE_ANALYSIS.md](FAILURE_ANALYSIS.md).

For planned improvements, see [ROADMAP.md](ROADMAP.md).