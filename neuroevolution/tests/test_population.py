
from neuroevolution.population import Population


def test_population():
    population = Population(population_size=100)

    # Test population size.
    assert len(population.individuals) == 100

    # Test independent individuals.
    first = population.individuals[0]
    second = population.individuals[1]

    assert first is not second

    assert not (
        first.weights_input_hidden is
        second.weights_input_hidden
    )

    # Test fitness evaluation.
    scores = list(range(100))
    population.evaluate_fitness(scores)

    best_individual, best_fitness = (
        population.get_best_individual()
    )

    assert best_individual is population.individuals[99]
    assert best_fitness == 99

    # Test tournament selection.
    for _ in range(20):
        parent = population.select_parent()
        assert parent in population.individuals

    print("Tournament selection: PASSED")

    # Test generation tracking.
    new_individuals = [
        individual.copy()
        for individual in population.individuals
    ]

    population.next_generation(new_individuals)

    assert population.generation == 1
    assert len(population.individuals) == 100
    assert all(
        score is None for score in population.fitness_scores
    )

    print("Population initialization: PASSED")
    print("Individual independence: PASSED")
    print("Fitness evaluation: PASSED")
    print("Best individual selection: PASSED")
    print("Generation tracking: PASSED")


if __name__ == "__main__":
    test_population()
