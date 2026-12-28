# Roadmap

## Current Position

V3.1 remains the stable reference controller.

It achieved: - Average 158.00 pipes on seeds 42--71. - Frame-limit
survival in all 30 episodes on seeds 42--71. - Frame-limit survival in
29/30 episodes on the independent seeds 100--129.

V3.2 and V3.3 are preserved scoring experiments. Neither outperformed
V3.1 in the completed evaluations.

V4 is a reachability-based prototype. It survived one 6000-frame test on
seed 42, but has not received a multi-seed evaluation and is currently
on hold.

Do not modify or overwrite V3.1 while exploring new approaches.

## Next Development Track --- Neuroevolution From Scratch

The next agent will learn to play through an evolutionary process rather
than relying on hand-written control rules or MPC trajectory scoring.

The intended approach is neuroevolution: evolve the parameters of a
neural network over successive generations.

### Core Evolutionary Loop

1.  **Population:** Create a population of neural networks. Each
    individual has its own weights and biases.
2.  **Fitness evaluation:** Let each network play the game and assign a
    fitness score based on its performance.
3.  **Selection:** Prefer stronger individuals as parents while
    retaining enough diversity to explore alternatives.
4.  **Breeding / crossover:** Combine parameters from selected parents
    to create offspring.
5.  **Mutation:** Randomly modify some offspring parameters to introduce
    variation.
6.  **Elitism:** Preserve a small number of top individuals unchanged so
    the best result is not lost between generations.
7.  **Next generation:** Evaluate the new population and repeat.

The first implementation should be intentionally simple and
understandable. Avoid adding unnecessary algorithmic complexity before a
working evolutionary loop exists.

### Initial Design Decisions

The first implementation now uses the following choices:

- **Inputs:** all 12 normalized features from `FlappyBird-v0`, including
  the three nearest pipes, bird vertical position, vertical velocity, and
  rotation.
- **Network:** 12 input neurons, 8 hidden neurons, and 1 sigmoid output.
- **Action mapping:** output values at least 0.5 mean flap (`1`); lower
  values mean do nothing (`0`).
- **Population:** 100 individuals by default.
- **Selection:** tournament selection with a tournament size of 3.
- **Crossover:** uniform parameter-wise crossover.
- **Mutation:** Gaussian perturbations with a default mutation rate of
  0.1 and mutation strength of 0.1.
- **Elitism:** preserve the best 5 individuals by default.
- **Fitness:** `pipes_passed + frames_survived / max_frames`.
- **Evaluation:** currently one episode per individual. The evaluator
  reuses one Gymnasium environment instance and resets it with the
  requested seed.

These are initial implementation settings, not claims that the settings
are optimal.

### Implementation Status

- [x] Implement the feedforward neural network and parameter copying.
- [x] Implement population initialization and fitness storage.
- [x] Implement tournament selection, uniform crossover, and mutation.
- [x] Implement elitism and next-generation creation.
- [x] Implement single-individual environment evaluation.
- [x] Move neuroevolution code and tests into the dedicated
      `neuroevolution/` package.
- [ ] Evaluate every individual in a population and connect results to
      `Population.evaluate_fitness()`.
- [ ] Run successive generations and record generation statistics.
- [ ] Evaluate individuals across multiple seeds.
- [ ] Save and reload population checkpoints.

### Experimental Discipline

-   Keep the evolutionary agent separate from V1--V4.
-   Preserve V3.1 as the model-based stable baseline.
-   Start with a small population and short development runs to validate
    the loop.
-   Record generation number, best fitness, average fitness, and
    survival/progress metrics.
-   Use consistent seeds when comparing generations or parameter
    changes.
-   Test the best evolved agent on independent seeds before making
    robustness claims.
-   Save checkpoints so promising populations are not lost.
-   Change one major evolutionary setting at a time when running
    controlled experiments.

## Deferred Work --- V4 Reachability

V4 is on hold rather than abandoned.

Possible future work: - Profile the reachability expansion to identify
the main runtime cost. - Revisit state deduplication precision and its
effect on search size and safety. - Improve exploration efficiency
without changing the meaning of the reachability test. - Run a
multi-seed evaluation only after runtime is manageable.

Any optimization must be checked against the current seed 42 behaviour
and then evaluated across multiple seeds.

## Longer-Term Directions

After the first evolutionary agent works: - Compare evolved neural
networks with the V1--V4 model-based and rule-based agents. - Study the
effect of population size, selection pressure, crossover, and
mutation. - Consider other learning approaches, including reinforcement
learning, as separate experiments. - Explore visual perception and
external game interaction only after the current observation-based agent
is well understood.

## Versioning and Project Discipline

-   Keep V1, V2, V3, V3.1, V3.2, V3.3, and V4 available for comparison.
-   Keep V3.1 unchanged as the stable reference.
-   Give each meaningful experiment its own agent and evaluation script.
-   Record configuration, seed set, aggregate metrics, runtime, and
    failure observations.
-   Separate implementation commits from evaluation-result documentation
    commits when practical.
