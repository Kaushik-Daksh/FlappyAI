
class AlgorithmicAgent:

    def __init__(self, tolerance=0.03):
        self.tolerance = tolerance

    def choose_action(self, observation):

        # Extract relevant information
        gap_top = observation[1]
        gap_bottom = observation[2]
        bird_y = observation[9]

        # Calculate the centre of the pipe gap
        gap_center = (gap_top + gap_bottom) / 2

        # Decide whether to flap
        if bird_y > gap_center + self.tolerance:
            return 1

        return 0
