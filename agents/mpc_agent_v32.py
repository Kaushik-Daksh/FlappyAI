class MPCAgentV32:
    """Experimental MPC agent with early pipe-gap alignment scoring.

    Physics simulation, collision detection, beam search, and emergency
    behaviour are retained from MPCAgentV31. The scoring function adds
    a gradual alignment cost while a pipe approaches the bird, before
    horizontal overlap begins.
    """

    def __init__(
        self,
        horizon=30,
        beam_width=20,
        flap_penalty=0.15,
        safety_margin=3,
        alignment_weight=0.5,
        alignment_distance=120,
    ):
        self.horizon = horizon
        self.beam_width = beam_width
        self.flap_penalty = flap_penalty
        self.safety_margin = safety_margin
        self.alignment_weight = alignment_weight
        self.alignment_distance = alignment_distance

        self.gravity = 1
        self.flap_velocity = -9
        self.max_velocity = 10
        self.pipe_speed = 4

        self.screen_width = 288
        self.screen_height = 512
        self.ground_y = 404.48

        self.bird_x = 57
        self.bird_width = 34
        self.bird_height = 24
        self.pipe_width = 52

        # Diagnostic mode is disabled by default.
        self.debug = False
        self.last_debug = None

    def simulate_step(self, bird_y, velocity, action):

        if action == 1:
            velocity = self.flap_velocity
        else:
            velocity = min(
                velocity + self.gravity,
                self.max_velocity
            )

        bird_y += velocity

        return bird_y, velocity

    def get_pipes(self, observation):

        pipes = []

        for i in range(0, 9, 3):

            pipe_x = observation[i] * self.screen_width
            gap_top = observation[i + 1] * self.screen_height
            gap_bottom = observation[i + 2] * self.screen_height

            pipes.append({
                "x": pipe_x,
                "top": gap_top,
                "bottom": gap_bottom,
            })

        return pipes

    def check_collision(self, bird_y, pipe_x, gap_top, gap_bottom):

        bird_right = self.bird_x + self.bird_width
        bird_bottom = bird_y + self.bird_height

        pipe_right = pipe_x + self.pipe_width

        horizontal_overlap = (
            bird_right > pipe_x
            and self.bird_x < pipe_right
        )

        if not horizontal_overlap:
            return False

        vertical_collision = (
            bird_y < gap_top + self.safety_margin
            or bird_bottom > gap_bottom - self.safety_margin
        )

        return vertical_collision

    def emergency_action(self, bird_y, velocity, pipes):

        best_action = 0
        best_cost = float("inf")

        for action in (0, 1):

            next_y, next_velocity = self.simulate_step(
                bird_y,
                velocity,
                action
            )

            cost = 0

            if next_y < 0:
                cost += abs(next_y) * 10

            if next_y + self.bird_height >= self.ground_y - 1:
                cost += 10000

            for pipe in pipes:

                horizontal_distance = (
                    pipe["x"] - (self.bird_x + self.bird_width)
                )

                if horizontal_distance > 100:
                    continue

                bird_center = next_y + self.bird_height / 2
                gap_center = (pipe["top"] + pipe["bottom"]) / 2

                cost += abs(bird_center - gap_center)

                if self.check_collision(
                    next_y,
                    pipe["x"],
                    pipe["top"],
                    pipe["bottom"]
                ):
                    cost += 10000

            if cost < best_cost:
                best_cost = cost
                best_action = action

        return best_action

    def alignment_cost(self, bird_y, pipes, future_frame):
        """Penalize distance from an approaching gap centre.

        The penalty begins when the pipe is within alignment_distance
        pixels of the bird's right edge. It increases linearly as the
        pipe approaches, and remains at full weight during overlap.
        Pipes that have already passed the bird are ignored.
        """

        bird_right = self.bird_x + self.bird_width
        bird_center = bird_y + self.bird_height / 2

        total_cost = 0.0

        for pipe in pipes:

            future_pipe_x = (
                pipe["x"] - self.pipe_speed * future_frame
            )

            pipe_right = future_pipe_x + self.pipe_width

            horizontal_overlap = (
                bird_right > future_pipe_x
                and self.bird_x < pipe_right
            )

            if horizontal_overlap:
                proximity_weight = 1.0
            else:
                horizontal_distance = future_pipe_x - bird_right

                if (
                    horizontal_distance < 0
                    or horizontal_distance > self.alignment_distance
                ):
                    continue

                proximity_weight = (
                    1.0
                    - horizontal_distance / self.alignment_distance
                )

            gap_center = (pipe["top"] + pipe["bottom"]) / 2
            alignment_error = abs(bird_center - gap_center)

            total_cost += (
                self.alignment_weight
                * alignment_error
                * proximity_weight
            )

        return total_cost

    def choose_action(self, observation):

        bird_y = observation[9] * self.screen_height
        velocity = observation[10] * self.max_velocity

        pipes = self.get_pipes(observation)

        beam = [
            (bird_y, velocity, None, 0.0)
        ]

        # These values are collected only when debug mode is enabled.
        beam_history = [] if self.debug else None

        for future_frame in range(1, self.horizon + 1):

            candidates = []

            for state_y, state_velocity, first_action, cost in beam:

                for action in (0, 1):

                    next_y, next_velocity = self.simulate_step(
                        state_y,
                        state_velocity,
                        action
                    )

                    if next_y < 0:
                        continue

                    if next_y + self.bird_height >= self.ground_y - 1:
                        continue

                    next_cost = cost + (
                        self.flap_penalty if action == 1 else 0
                    )

                    collision = False

                    for pipe in pipes:

                        future_pipe_x = (
                            pipe["x"] - self.pipe_speed * future_frame
                        )

                        if self.check_collision(
                            next_y,
                            future_pipe_x,
                            pipe["top"],
                            pipe["bottom"]
                        ):
                            collision = True
                            break

                    if collision:
                        continue

                    # New in V3.2: score early alignment with approaching
                    # gaps, not only gaps already overlapping the bird.
                    next_cost += self.alignment_cost(
                        next_y,
                        pipes,
                        future_frame
                    )

                    if first_action is None:
                        next_first_action = action
                    else:
                        next_first_action = first_action

                    candidates.append((
                        next_y,
                        next_velocity,
                        next_first_action,
                        next_cost
                    ))

            if self.debug:
                beam_history.append({
                    "future_frame": future_frame,
                    "beam_before": len(beam),
                    "candidates_after_filtering": len(candidates),
                })

            if not candidates:

                emergency = self.emergency_action(
                    bird_y,
                    velocity,
                    pipes
                )

                if self.debug:
                    self.last_debug = {
                        "status": "beam_empty",
                        "bird_y": bird_y,
                        "velocity": velocity,
                        "failure_future_frame": future_frame,
                        "beam_history": beam_history,
                        "emergency_action": emergency,
                    }

                return emergency

            candidates.sort(key=lambda state: state[3])

            beam = candidates[:self.beam_width]

        best_state = min(beam, key=lambda state: state[3])

        if self.debug:
            self.last_debug = {
                "status": "success",
                "bird_y": bird_y,
                "velocity": velocity,
                "beam_history": beam_history,
                "selected_action": best_state[2],
            }

        return best_state[2]
