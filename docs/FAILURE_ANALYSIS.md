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

## 4. Questions for Further Investigation

- When does V3.1 first run out of valid candidate trajectories?
- When and how often does emergency behaviour activate?
- Does the planner recognize that the bird is too high before reaching the pipe?
- How early should alignment with the next gap begin?
- Can reachability be estimated accurately enough to reject impossible trajectories?

These questions will guide the V3.2 investigation.