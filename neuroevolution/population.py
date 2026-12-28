
import math
import random

import numpy as np

from .neural_network import NeuralNetwork


class Population:
    def __init__(
        self,
        population_size=100,
        input_size=12,
        hidden_size=8,
        output_size=1,
        tournament_size=3,
        mutation_rate=0.1,
        mutation_strength=0.1,
        elite_count=5,
    ):
        if population_size <= 0:
            raise ValueError("Population size must be positive.")

        if tournament_size <= 0 or tournament_size > population_size:
            raise ValueError("Invalid tournament size.")

        if not 0 <= mutation_rate <= 1:
            raise ValueError("Invalid mutation rate.")

        if mutation_strength < 0:
            raise ValueError("Mutation strength cannot be negative.")

        if not 0 <= elite_count < population_size:
            raise ValueError("Invalid elite count.")

        self.population_size = population_size
        self.input_size = input_size
        self.hidden_size = hidden_size
        self.output_size = output_size

        self.tournament_size = tournament_size
        self.mutation_rate = mutation_rate
        self.mutation_strength = mutation_strength
        self.elite_count = elite_count

        self.generation = 0

        self.individuals = [
            NeuralNetwork(
                input_size=input_size,
                hidden_size=hidden_size,
                output_size=output_size,
            )
            for _ in range(population_size)
        ]

        self.fitness_scores = [None] * population_size

    def evaluate_fitness(self, fitness_scores):
        if len(fitness_scores) != self.population_size:
            raise ValueError(
                "Fitness score count must match population size."
            )

        if any(
            score is None
            or not isinstance(score, (int, float))
            or not math.isfinite(score)
            for score in fitness_scores
        ):
            raise ValueError("Fitness scores must be finite numbers.")

        self.fitness_scores = list(fitness_scores)

    def get_best_individual(self):
        if any(score is None for score in self.fitness_scores):
            raise ValueError("Population has not been fully evaluated.")

        best_index = max(
            range(self.population_size),
            key=lambda index: self.fitness_scores[index],
        )

        return (
            self.individuals[best_index],
            self.fitness_scores[best_index],
        )

    def select_parent(self):
        if any(score is None for score in self.fitness_scores):
            raise ValueError("Evaluate the population first.")

        tournament_indices = random.sample(
            range(self.population_size),
            self.tournament_size,
        )

        winner_index = max(
            tournament_indices,
            key=lambda index: self.fitness_scores[index],
        )

        return self.individuals[winner_index]

    def crossover(self, parent_a, parent_b):
        parameters_a = parent_a.get_parameters()
        parameters_b = parent_b.get_parameters()

        if parameters_a.keys() != parameters_b.keys():
            raise ValueError("Parent parameters do not match.")

        child_parameters = {}

        for name in parameters_a:
            if parameters_a[name].shape != parameters_b[name].shape:
                raise ValueError(f"Parameter shapes differ for {name}.")

            mask = np.random.random(
                parameters_a[name].shape
            ) < 0.5

            child_parameters[name] = np.where(
                mask,
                parameters_a[name],
                parameters_b[name],
            )

        child = NeuralNetwork(
            input_size=self.input_size,
            hidden_size=self.hidden_size,
            output_size=self.output_size,
        )

        child.set_parameters(child_parameters)

        return child

    def mutate(self, individual):
        parameters = individual.get_parameters()

        for name, values in parameters.items():
            mask = np.random.random(values.shape) < self.mutation_rate

            mutations = np.random.normal(
                loc=0.0,
                scale=self.mutation_strength,
                size=values.shape,
            )

            values += mask * mutations

        individual.set_parameters(parameters)

        return individual

    def evolve(self):
        if any(score is None for score in self.fitness_scores):
            raise ValueError("Evaluate the population before evolving.")

        ranked_indices = sorted(
            range(self.population_size),
            key=lambda index: self.fitness_scores[index],
            reverse=True,
        )

        new_individuals = []

        for index in ranked_indices[:self.elite_count]:
            new_individuals.append(
                self.individuals[index].copy()
            )

        while len(new_individuals) < self.population_size:
            parent_a = self.select_parent()
            parent_b = self.select_parent()

            child = self.crossover(parent_a, parent_b)
            child = self.mutate(child)

            new_individuals.append(child)

        self.next_generation(new_individuals)

    def next_generation(self, new_individuals):
        if len(new_individuals) != self.population_size:
            raise ValueError("Incorrect new population size.")

        if not all(
            isinstance(individual, NeuralNetwork)
            for individual in new_individuals
        ):
            raise TypeError("Invalid individual in new population.")

        self.individuals = new_individuals
        self.fitness_scores = [None] * self.population_size
        self.generation += 1
