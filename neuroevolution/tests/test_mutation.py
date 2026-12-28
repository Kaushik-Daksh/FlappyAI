
import numpy as np

from neuroevolution.population import Population


def test_mutation():
    population = Population(
        population_size=10,
        mutation_rate=1.0,
        mutation_strength=0.1,
    )

    individual = population.individuals[0].copy()
    original_parameters = individual.get_parameters()

    population.mutate(individual)

    mutated_parameters = individual.get_parameters()

    # Every parameter should change when mutation rate is 100%.
    for name in original_parameters:
        assert np.all(
            original_parameters[name] != mutated_parameters[name]
        )

    print("Mutation execution: PASSED")
    print("Parameter modification: PASSED")

    # Test that zero mutation rate preserves parameters.
    population.mutation_rate = 0.0

    unchanged = individual.copy()
    before = unchanged.get_parameters()

    population.mutate(unchanged)
    after = unchanged.get_parameters()

    for name in before:
        assert np.array_equal(before[name], after[name])

    print("Zero mutation rate: PASSED")


if __name__ == "__main__":
    test_mutation()
