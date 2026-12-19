# Failure Analysis

This document records important failures encountered during FlappyAI development and the lessons learned from them.

## 1. Predictive Agent V2

**File:** `agents/predictive_agent.py`

**Evaluation:** Seeds 42–71, 30 episodes.

**Result:** All 30 episodes ended at frame 50 without passing a pipe.

### Observed problems

- The prediction model did not correctly account for the arrival time of future pipes.
- It treated the current gap as relevant throughout the prediction horizon.
- It did not adequately account for future pipe positions and collision geometry.

### Lesson

Predicting bird movement alone is insufficient. A useful controller must predict the interaction between the bird and moving obstacles over time.

---

## 2. MPC Agent V3

**File:** `agents/mpc_agent.py`

V3 performed very well on the initial evaluation set but showed weaker generalization on independent seeds.

### Observed problems

- One failure occurred in seeds 42–71.
- Nine failures occurred in seeds 100–129.
- The emergency fallback was relatively crude.
- The controller did not always find a safe trajectory through upcoming gaps.

### Lesson

A controller that performs well on one set of seeds may still have significant weaknesses on unseen scenarios.

---

## 3. MPC Agent V3.1 — Seed 117

**File:** `agents/mpc_agent_v31.py`

**Seed:** 117  
**Frames survived:** 1,591  
**Pipes passed:** 41

This was the only failure in the V3.1 independent validation set.

### Collision details

At the time of collision:

- Bird X: 57
- Bird Y: 160
- Bird vertical velocity: 0
- Relevant pipe X: 89.6
- Gap top: 170
- Gap bottom: 270

The bird's vertical bounds extended approximately from Y = 160 to Y = 184.

It therefore overlapped the upper pipe by approximately 10 pixels while horizontally intersecting it.

### Final frames

| Frame | Bird Y | Velocity | Pipe X | Action |
|---|---:|---:|---:|---:|
| 1589 | 139 | 5 | 101.6 | 0 |
| 1590 | 145 | 6 | 97.6 | 0 |
| 1591 | 152 | 7 | 93.6 | 0 |

After the final step, the bird reached Y = 160 and collided with the upper pipe.

### Likely underlying issue

The controller did not align the bird with the upcoming gap early enough.

Although the next pipe was already observable, the alignment penalty primarily became relevant during horizontal overlap. By then, the bird was too high to safely enter the gap.

Flapping would have pushed the bird even higher, so changing only the final action would not have solved the problem.

### Key lesson

The controller needs to consider whether the bird can reach a future gap safely, rather than evaluating only immediate collision avoidance.

---

## 4. V3.1 Parameter Experiments

Four configurations were evaluated on seeds 42–71, each for 30 episodes with a 6,000-frame limit.

| Horizon | Beam width | Average pipes | Frame-limit episodes | Game-over episodes |
|---:|---:|---:|---:|---:|
| 30 | 20 | 158.00 | 30/30 | 0/30 |
| 30 | 100 | 150.80 | 27/30 | 3/30 |
| 60 | 20 | 113.37 | 13/30 | 17/30 |
| 60 | 100 | 102.70 | 14/30 | 16/30 |

### Confirmed observations

- The original horizon 30 / beam width 20 configuration performed best in this comparison.
- Increasing beam width to 100 at horizon 30 reduced frame-limit survival from 30/30 to 27/30.
- Increasing horizon to 60 at beam width 20 reduced frame-limit survival to 13/30.
- The horizon 60 / beam width 100 configuration reached the frame limit in 14/30 episodes.
- The wider beam configurations took substantially longer to evaluate.

### Hypotheses requiring further investigation

- A larger beam may retain more candidates without improving the ranking quality, so additional search does not necessarily produce better actions.
- The current scoring function may favour low flap usage over early preparation for an upcoming gap.
- The observation contains three pipe pairs. A longer planning horizon may extend beyond the useful prediction range of those observed pipes. This is a plausible limitation, but these experiments alone do not prove it caused the regressions.

The parameter experiments show that increasing search depth or width is not, by itself, a reliable improvement. They do not isolate the internal cause of each failure.

---

## 5. V3.1 Planner Scoring and Fallback Limitations

Inspection of `agents/mpc_agent_v31.py` identified several areas for investigation.

### Current trajectory scoring

- Flapping adds a fixed cost of `flap_penalty`.
- Gap-centre alignment cost is added only when the simulated bird horizontally overlaps a pipe.
- Consequently, the planner does not explicitly reward early alignment while a pipe is still approaching.

This supports the hypothesis that a candidate can be ranked favourably for avoiding flaps even when it is not preparing well for a future gap.

### Pipe prediction range

The planner moves the three observed pipe pairs horizontally during simulation. It does not generate additional pipe pairs beyond those present in the observation.

Longer horizons therefore need careful treatment because they may extend beyond the range represented by the observed pipes. The effect of this limitation has not yet been isolated experimentally.

### Emergency behaviour

When the beam becomes empty, the emergency controller compares only the two immediate next actions. It uses bird position, pipe proximity, and collision checks for that next step, but does not search a multi-frame recovery trajectory.

This may be insufficient when the bird has already entered a state from which a safe recovery requires planning several frames ahead.

### Scope of the first V3.2 experiment

The first V3.2 experiment will change trajectory scoring only by introducing an alignment cost before horizontal overlap. Physics simulation, collision detection, beam-search structure, and emergency behaviour will remain unchanged so that the scoring change can be evaluated independently.

---

## 6. Questions for Further Investigation

- When does V3.1 first run out of valid candidate trajectories?
- When and how often does emergency behaviour activate?
- Does the planner recognize that the bird is too high before reaching the pipe?
- How early should alignment with the next gap begin?
- Can reachability be estimated accurately enough to reject impossible trajectories?
- Does early alignment scoring improve results without introducing regressions on previously successful seeds?
- How should planning account for pipes that are not represented in the current observation?

These questions will guide the V3.2 investigation.
