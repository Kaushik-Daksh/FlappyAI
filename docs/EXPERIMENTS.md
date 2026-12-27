# Experiments

This document records the main evaluation results for FlappyAI. Results
should always be interpreted in the context of their seed set, episode
limit, and agent configuration.

## Evaluation Conventions

Unless otherwise stated: - Environment: `FlappyBird-v0` - Episode frame
limit: 6000 - One episode per listed seed - A frame-limit episode means
the agent survived until the imposed 6000-frame limit. - Runtime is the
total wall-clock time reported by the evaluation script.

## V1 --- Algorithmic Baseline

Initial 10-episode run: - Average pipes: 7.2 - Best: 16 - Worst: 2 -
Average frames: 319.7

Later 30-episode run, seeds 42--71: - Average pipes: 3.73 - Best: 13 -
Worst: 1 - Average frames: 189.43

The difference between these results reinforces the need to compare
agents on identical seed sets.

## V2 --- Basic Predictive Controller

30 episodes, seeds 42--71: - Average pipes: 0 - All 30 episodes failed
at frame 50.

This version was unsuccessful and is preserved as a historical
experiment.

## V3 --- MPC Beam-Search Controller

### Seeds 42--71

  Metric                     Result
  ---------------------- ----------
  Average pipes              157.33
  Best                          158
  Worst                         138
  Average frames             5974.1
  Frame-limit episodes        29/30
  Game-over episodes           1/30
  Runtime                  222.44 s

### Seeds 100--129

  Metric                      Result
  ---------------------- -----------
  Average pipes               138.43
  Best                           158
  Worst                           13
  Average frames             5263.90
  Frame-limit episodes         21/30
  Game-over episodes            9/30
  Runtime                  1213.54 s

## V3.1 --- Safety-Margin and Emergency-Action Controller

### Seeds 42--71

  Metric                     Result
  ---------------------- ----------
  Average pipes              158.00
  Best                          158
  Worst                         158
  Average frames            6000.00
  Frame-limit episodes        30/30
  Game-over episodes           0/30
  Runtime                  225.59 s

### Seeds 100--129

  Metric                     Result
  ---------------------- ----------
  Average pipes              154.10
  Best                          158
  Worst                          41
  Average frames            5853.03
  Frame-limit episodes        29/30
  Game-over episodes           1/30
  Runtime                  213.51 s

Across these two 30-episode seed sets, V3.1 reached the frame limit in
59/60 episodes.

## V3.1 --- Horizon and Beam-Width Sweep

All four configurations used seeds 42--71 and a 6000-frame episode
limit.

  -------------------------------------------------------------------------------
    Horizon    Beam   Average    Best   Worst   Average   Frame    Game   Runtime
              Width     Pipes                    Frames   Limit    Over 
  --------- ------- --------- ------- ------- --------- ------- ------- ---------
         30      20    158.00     158     158   6000.00   30/30    0/30  225.59 s

         30     100    150.80     158      62   5728.60   27/30    3/30 1510.48 s

         60      20    113.37     158       2   4323.60   13/30   17/30  354.25 s

         60     100    102.70     158       9   3920.50   14/30   16/30 1439.43 s
  -------------------------------------------------------------------------------

### Observations

-   Horizon 30 / beam width 20 was the strongest and fastest of the
    tested configurations.
-   Increasing beam width to 100 made the search substantially slower
    and reduced average performance.
-   Increasing the horizon to 60 also reduced performance for both
    tested beam widths.
-   A larger search does not automatically produce a better controller;
    candidate ranking quality and the accuracy and coverage of the model
    remain important.

These results do not establish the cause of the regressions. Possible
explanations are discussed as hypotheses in `FAILURE_ANALYSIS.md`.

## V3.2 --- Early-Alignment Scoring

### Configuration

-   Seeds: 42--71
-   Episodes: 30
-   Horizon: 30
-   Beam width: 20
-   Maximum frames per episode: 6000
-   Alignment weight: 0.5
-   Alignment distance: 120 px

### Aggregate Results

  Metric                   V3.1 Baseline       V3.2   Difference
  ---------------------- --------------- ---------- ------------
  Average pipes                   158.00      62.93       −95.07
  Best                               158        158            0
  Worst                              158          4         −154
  Average frames                 6000.00    2418.30     −3581.70
  Frame-limit episodes             30/30       3/30          −27
  Game-over episodes                0/30      27/30          +27
  Runtime                       225.59 s   289.65 s     +64.06 s

### Per-Seed Results

    Seed   Pipes   Frames Outcome
  ------ ------- -------- -------------
      42     148     5623 Game over
      43      37     1442 Game over
      44     158     6000 Frame limit
      45     158     6000 Frame limit
      46      34     1329 Game over
      47      37     1442 Game over
      48     148     5623 Game over
      49     110     4190 Game over
      50       7      312 Game over
      51       8      348 Game over
      52      47     1817 Game over
      53      22      877 Game over
      54      62     2382 Game over
      55      59     2269 Game over
      56     131     4981 Game over
      57      70     2685 Game over
      58      58     2233 Game over
      59      82     3137 Game over
      60       4      199 Game over
      61      35     1365 Game over
      62      92     3512 Game over
      63      19      764 Game over
      64      56     2156 Game over
      65      16      651 Game over
      66      32     1252 Game over
      67      19      764 Game over
      68     158     6000 Frame limit
      69      25      990 Game over
      70       7      312 Game over
      71      49     1894 Game over

### Result

V3.2 is a clear regression on this evaluation set.

Although three episodes reached the frame limit, the other 27 ended in
game over. The average performance fell from 158.00 pipes to 62.93.

The scoring change did not generalize across the tested seeds and should
not replace V3.1.

## V3.3 --- Bounded Early-Alignment Experiment

### Configuration

-   Seeds: 42--71
-   Episodes: 30
-   Horizon: 30
-   Beam width: 20
-   Maximum frames per episode: 6000
-   Early-alignment cost: bounded, with a maximum contribution of 2.0
-   Tested alignment weights: 0.1, 0.05, and 0.025

### Aggregate Results

  -------------------------------------------------------------------------------------
    Alignment   Average     Best    Worst   Average   Frame-limit   Game-over   Runtime
       weight     pipes                      frames      episodes    episodes 
  ----------- --------- -------- -------- --------- ------------- ----------- ---------
          0.1    153.07      158       10   5814.17         29/30        1/30  337.47 s

         0.05    155.67      158       88   5912.10         29/30        1/30  645.98 s

        0.025    146.17      158       26   5553.93         24/30        6/30  713.56 s
  -------------------------------------------------------------------------------------

### Result

None of the tested V3.3 weights matched the V3.1 baseline's 30/30
frame-limit survival on these seeds. The 0.05 weight had the strongest
V3.3 aggregate result, but still had one game over and a lower average
pipe count than V3.1.

Reducing the weight did not produce a monotonic improvement. V3.3 is
retained as an experiment and does not replace V3.1.

## V4 --- Reachability-Based Controller

### Approach

V4 explores safe future states rather than ranking trajectories with a
beam-search scoring function. It expands flap and no-flap actions,
removes states that collide, and compares the surviving reachable states
for each possible first action.

The state includes vertical position and velocity. The implementation
deduplicates states using rounded position and velocity, making the
search an approximation rather than an exact enumeration of all
continuous states.

### Seed 42 Test

  Metric                       Result
  ----------------------- -----------
  Seed                             42
  Frames survived                6000
  Total reward                 742.20
  Game over                        No
  Truncated                        No
  Total runtime              124.65 s
  Average decision time     20.760 ms

This was one episode, not a multi-seed evaluation. It demonstrates that
the prototype can survive the test episode on seed 42, but does not
establish general reliability.

### Runtime Context

V3.1's 30-episode evaluation on seeds 42--71 took 225.59 seconds in
total, or about 7.52 seconds per episode on average. V4's single seed 42
episode took 124.65 seconds. The implementations and evaluation scopes
differ, but this result identifies runtime as an important issue to
investigate before scaling V4 evaluation.

### Status

V4 is on hold. No multi-seed performance claim is made, and the
prototype is not considered a replacement for V3.1.

## Next Development Track --- Neuroevolution

The next planned experiment is a from-scratch evolutionary agent. A
population of neural networks will be evaluated, better-performing
individuals will be selected as parents, offspring will be created
through breeding/crossover, and mutation will introduce variation.
Fitness will guide successive generations.

This is a planned direction, not an evaluated result.
