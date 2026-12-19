
# Roadmap

## Current Position

V3.1 is the current stable baseline.

It achieved:
- Average 158.00 pipes on seeds 42–71.
- Frame-limit survival in all 30 episodes on seeds 42–71.
- Frame-limit survival in 29/30 episodes on the independent seeds 100–129.

V3.2 is retained as a failed scoring experiment.

Its early-alignment cost reduced average performance to 62.93 pipes and caused 27/30 episodes to end in game over on seeds 42–71.

Do not modify or overwrite V3.1 while developing the next version.

## Immediate Next Step — V3.3 Scoring Experiment

### Goal

Revisit early alignment without allowing the new term to overwhelm V3.1's existing scoring behaviour.

### Proposed Design

1. Preserve V3.1's overlap scoring exactly. During horizontal overlap, retain the existing gap-centre distance penalty:

   `0.5 * abs(bird_center - gap_center)`

2. Add only a small gradual early-alignment term for the nearest upcoming pipe.

3. Limit or shape the early-alignment contribution so that it cannot accumulate without bound across every simulated frame.

4. Avoid summing competing early-alignment costs from multiple upcoming pipes.

5. Keep V3.1's following components unchanged:
   - Physics simulation
   - Collision detection
   - Beam-search structure
   - Emergency action
   - Fallback behaviour

The proposed changes are hypotheses to test, not guaranteed improvements.

The first V3.3 implementation should be deliberately conservative.

### Controlled Evaluation

Use the same configuration as the V3.1 baseline:

- Seeds: 42–71
- Episodes: 30
- Horizon: 30
- Beam width: 20
- Maximum frames: 6000

Compare:
- Average, best, and worst pipes
- Average frames
- Frame-limit and game-over counts
- Runtime

Do not judge V3.3 by its best episode alone.

The primary comparison is aggregate survival against V3.1 on the same seeds.

If V3.3 regresses, preserve it as another experiment and investigate the scoring term before trying a different change.

## Subsequent Investigations

### 1. Reachability-Aware Control

Investigate whether the agent can determine if the bird can physically reach a safe vertical region before the pipe arrives.

This may help distinguish a gap that is currently desirable from one that is still reachable given the bird's velocity and remaining time.

### 2. Observation and Pipe-Prediction Limits

The environment observation exposes a finite number of upcoming pipes.

Investigate how planning horizon interacts with the number of visible pipe records and whether the controller is making decisions beyond the reliable information available to it.

### 3. Emergency Behaviour

Review cases where the beam becomes empty and the fallback action is used.

Determine whether fallback activation is expected near unavoidable collisions or indicates that the candidate scoring/search process is failing to retain useful trajectories.

### 4. Broader Evaluation

After a candidate improves on seeds 42–71, evaluate it on an independent seed set before considering it a replacement for V3.1.

## Longer-Term Direction

Once the model-based controller is well documented and stable, consider a learning-based agent such as DQN.

This should be a separate development track rather than a replacement for the current baseline.

The existing MPC agents and evaluation data can serve as interpretable baselines.

## Versioning and Experiment Discipline

- Keep V1, V2, V3, V3.1, and V3.2 available.
- Keep V3.1 unchanged as the stable reference.
- Give each meaningful experiment its own agent and evaluation script.
- Record configuration, seed set, aggregate metrics, runtime, and failure observations.
- Commit the implementation and its initial experiment setup separately from the later commit that records evaluation results when that separation is intentional.
