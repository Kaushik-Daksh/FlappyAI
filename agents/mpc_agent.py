
class MPCAgent:

    def __init__(
        self,
        horizon=60,
        beam_width=60,
        flap_penalty=0.15,
    ):
        self.horizon = horizon
        self.beam_width = beam_width
        self.flap_penalty = flap_penalty

        # Environment physics
        self.gravity = 1
        self.flap_velocity = -9
        self.max_velocity = 10
        self.pipe_speed = 4

        # Environment dimensions
        self.screen_width = 288
        self.screen_height = 512
        self.ground_y = 404.48

        # Collision dimensions
        self.bird_x = 57
        self.bird_width = 34
        self.bird_height = 24
        self.pipe_width = 52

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
            bird_y < gap_top
            or bird_bottom > gap_bottom
        )

        return vertical_collision

    def choose_action(self, observation):

        bird_y = observation[9] * self.screen_height
        velocity = observation[10] * self.max_velocity

        pipes = self.get_pipes(observation)

        # Each candidate contains:
        # (bird_y, velocity, first_action, accumulated_cost)

        beam = [
            (bird_y, velocity, None, 0.0)
        ]

        for future_frame in range(1, self.horizon + 1):

            candidates = []

            for state_y, state_velocity, first_action, cost in beam:

                for action in (0, 1):

                    next_y, next_velocity = self.simulate_step(
                        state_y,
                        state_velocity,
                        action
                    )

                    # Reject trajectories outside safe boundaries.
                    if next_y < 0:
                        continue

                    if next_y + self.bird_height >= self.ground_y - 1:
                        continue

                    next_cost = cost + (
                        self.flap_penalty if action == 1 else 0
                    )

                    collision = False

                    # Predict pipe positions at this future frame.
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

                        # Prefer passing near the centre of a gap.
                        bird_center = next_y + self.bird_height / 2
                        gap_center = (
                            pipe["top"] + pipe["bottom"]
                        ) / 2

                        horizontal_overlap = (
                            self.bird_x + self.bird_width > future_pipe_x
                            and self.bird_x < future_pipe_x + self.pipe_width
                        )

                        if horizontal_overlap:
                            next_cost += abs(
                                bird_center - gap_center
                            ) * 0.5

                    if collision:
                        continue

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

            if not candidates:
                # Emergency fallback if no safe trajectory survives.
                return 1 if bird_y > 200 else 0

            # Keep the lowest-cost candidate trajectories.
            candidates.sort(key=lambda state: state[3])

            beam = candidates[:self.beam_width]

        # Select the first action of the best complete trajectory.
        best_state = min(beam, key=lambda state: state[3])

        return best_state[2]
