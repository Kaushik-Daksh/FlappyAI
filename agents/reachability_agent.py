
class ReachabilityAgent:

    def __init__(
        self,
        horizon=30,
        safety_margin=3,
        position_precision=1,
        velocity_precision=1,
    ):
        self.horizon = horizon
        self.safety_margin = safety_margin
        self.position_precision = position_precision
        self.velocity_precision = velocity_precision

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

    def is_safe(self, bird_y, pipes, future_frame):

        if bird_y < 0:
            return False

        if bird_y + self.bird_height >= self.ground_y - 1:
            return False

        for pipe in pipes:

            future_pipe_x = (
                pipe["x"] - self.pipe_speed * future_frame
            )

            if self.check_collision(
                bird_y,
                future_pipe_x,
                pipe["top"],
                pipe["bottom"]
            ):
                return False

        return True

    def state_key(self, bird_y, velocity):

        rounded_y = round(
            bird_y / self.position_precision
        )

        rounded_velocity = round(
            velocity / self.velocity_precision
        )

        return rounded_y, rounded_velocity

    def explore_branch(
        self,
        bird_y,
        velocity,
        first_action,
        pipes,
    ):

        next_y, next_velocity = self.simulate_step(
            bird_y,
            velocity,
            first_action
        )

        if not self.is_safe(next_y, pipes, 1):
            return {
                "depth": 0,
                "state_count": 0,
                "first_action": first_action,
            }

        reachable = {
            self.state_key(next_y, next_velocity): (
                next_y,
                next_velocity
            )
        }

        deepest_frame = 1

        for future_frame in range(2, self.horizon + 1):

            next_reachable = {}

            for state_y, state_velocity in reachable.values():

                for action in (0, 1):

                    candidate_y, candidate_velocity = (
                        self.simulate_step(
                            state_y,
                            state_velocity,
                            action
                        )
                    )

                    if not self.is_safe(
                        candidate_y,
                        pipes,
                        future_frame
                    ):
                        continue

                    key = self.state_key(
                        candidate_y,
                        candidate_velocity
                    )

                    if key not in next_reachable:
                        next_reachable[key] = (
                            candidate_y,
                            candidate_velocity
                        )

            if not next_reachable:
                break

            reachable = next_reachable
            deepest_frame = future_frame

        return {
            "depth": deepest_frame,
            "state_count": len(reachable),
            "first_action": first_action,
        }

    def choose_action(self, observation):

        bird_y = observation[9] * self.screen_height
        velocity = observation[10] * self.max_velocity

        pipes = self.get_pipes(observation)

        no_flap = self.explore_branch(
            bird_y,
            velocity,
            0,
            pipes
        )

        flap = self.explore_branch(
            bird_y,
            velocity,
            1,
            pipes
        )

        results = [no_flap, flap]

        best = max(
            results,
            key=lambda result: (
                result["depth"],
                result["state_count"],
                -result["first_action"],
            )
        )

        self.last_debug = {
            "no_flap": no_flap,
            "flap": flap,
            "selected_action": best["first_action"],
        }

        return best["first_action"]
