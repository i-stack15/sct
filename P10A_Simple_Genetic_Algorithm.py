"""Required packages: None (Python standard library only)."""

import random
import string

TARGET = "Mithilesh Chauhan"
POPULATION_SIZE = 100
GENES = string.ascii_letters + string.digits + " .,!?-"
ELITE_PERCENT = 10
MAX_GENERATIONS = 10000

class Individual:
    def __init__(self, chromosome):
        self.chromosome = chromosome
        self.fitness = self.calculate_fitness()

    @staticmethod
    def random_chromosome():
        return [random.choice(GENES) for _ in TARGET]

    def calculate_fitness(self):
        return sum(a != b for a, b in zip(self.chromosome, TARGET))

    def mate(self, other):
        child = []
        for gene1, gene2 in zip(self.chromosome, other.chromosome):
            probability = random.random()
            if probability < 0.45:
                child.append(gene1)
            elif probability < 0.90:
                child.append(gene2)
            else:
                child.append(random.choice(GENES))
        return Individual(child)

    def text(self):
        return "".join(self.chromosome)

population = [Individual(Individual.random_chromosome()) for _ in range(POPULATION_SIZE)]

for generation in range(1, MAX_GENERATIONS + 1):
    population.sort(key=lambda individual: individual.fitness)
    best = population[0]
    print(f"Generation: {generation} | String: {best.text()} | Fitness: {best.fitness}")
    if best.fitness == 0:
        break

    elite_count = max(1, POPULATION_SIZE * ELITE_PERCENT // 100)
    new_population = population[:elite_count]
    while len(new_population) < POPULATION_SIZE:
        parent1, parent2 = random.choices(population[:POPULATION_SIZE // 2], k=2)
        new_population.append(parent1.mate(parent2))
    population = new_population

"""Description: Uses selection, crossover, mutation, and elitism to evolve a population toward the target phrase."""
