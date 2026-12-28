
import numpy as np

from neuroevolution.population import Population


def test_crossover():
    population = Population(population_size=10)

    parent_a = population.individuals[0]
    parent_b = population.individuals[1]

    child = population.crossover(parent_a, parent_b)

    parameters_a = parent_a.get_parameters()
    parameters_b = parent_b.get_parameters()
    child_parameters = child.get_parameters()

    # Check that every child parameter came from a parent.
    for name in parameters_a:
        child_values = child_parameters[name]

        inherited_from_a = np.isin(
            child_values, parameters_a[name]
        )

        inherited_from_b = np.isin(
            child_values, parameters_b[name]
        )

        assert np.all(inherited_from_a | inherited_from_b)

    # Child must be an independent network.
    assert child is not parent_a
    assert child is not parent_b

    print("Offspring creation: PASSED")
    print("Parameter inheritance: PASSED")
    print("Network independence: PASSED")


if __name__ == "__main__":
    test_crossover()
