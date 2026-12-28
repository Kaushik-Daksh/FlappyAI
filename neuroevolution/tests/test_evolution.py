
import numpy as np

from neuroevolution.population import Population


def test_evolution():
    population = Population(population_size=100)

    # Give each individual a different fitness score.
    fitness_scores = list(range(100))

    population.evaluate_fitness(fitness_scores)

    # Preserve a copy of the best individual.
    best_individual, best_fitness = (
        population.get_best_individual()
    )

    best_parameters = best_individual.get_parameters()

    # Evolve the population.
    population.evolve()

    assert population.generation == 1
    assert len(population.individuals) == 100

    assert all(
        score is None for score in population.fitness_scores
    )

    # The best individual must survive through elitism.
    elite = population.individuals[0]

    elite_parameters = elite.get_parameters()

    for name in best_parameters:
        assert np.array_equal(
            best_parameters[name],
            elite_parameters[name],
        )

    # Elite must be an independent copy.
    assert elite is not best_individual

    print("Evolution execution: PASSED")
    print("Population size preservation: PASSED")
    print("Generation increment: PASSED")
    print("Fitness reset: PASSED")
    print("Elitism: PASSED")
    print("Elite independence: PASSED")


if __name__ == "__main__":
    test_evolution()
