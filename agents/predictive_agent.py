
class PredictiveAgent:

    def __init__(self, margin=15, prediction_frames=30):
        self.margin = margin
        self.prediction_frames = prediction_frames

        self.gravity = 1
        self.flap_velocity = -9
        self.max_velocity = 10

        self.screen_height = 512
        self.screen_width = 288

    def simulate(self, bird_y, bird_velocity, flap):

        if flap:
            bird_velocity = self.flap_velocity

        positions = []

        for _ in range(self.prediction_frames):

            if bird_velocity < self.max_velocity:
                bird_velocity += self.gravity

            bird_y += bird_velocity
            positions.append(bird_y)

        return positions

    def choose_action(self, observation):

        # Convert normalized observations into pixels
        bird_y = observation[9] * self.screen_height
        bird_velocity = observation[10] * self.max_velocity

        gap_top = observation[1] * self.screen_height
        gap_bottom = observation[2] * self.screen_height

        # Keep a safety margin inside the gap
        safe_top = gap_top + self.margin
        safe_bottom = gap_bottom - self.margin

        # Simulate both possible actions
        no_flap = self.simulate(
            bird_y, bird_velocity, flap=False
        )

        flap = self.simulate(
            bird_y, bird_velocity, flap=True
        )

        # Measure how safely each trajectory stays inside the gap
        def trajectory_cost(positions):

            cost = 0

            for y in positions:

                if y < safe_top:
                    cost += safe_top - y

                elif y > safe_bottom:
                    cost += y - safe_bottom

            return cost

        no_flap_cost = trajectory_cost(no_flap)
        flap_cost = trajectory_cost(flap)

        if flap_cost < no_flap_cost:
            return 1

        return 0
