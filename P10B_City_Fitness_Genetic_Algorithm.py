"""Required packages: numpy, pandas, matplotlib. Install with: python -m pip install numpy pandas matplotlib"""

import math
import random
import operator
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

class City:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance(self, city):
        return math.hypot(self.x - city.x, self.y - city.y)

    def __repr__(self):
        return f"({self.x},{self.y})"

class Fitness:
    def __init__(self, route):
        self.route = route
        self.distance = 0.0
        self.fitness = 0.0

    def route_distance(self):
        if self.distance == 0:
            self.distance = sum(
                self.route[i].distance(self.route[(i + 1) % len(self.route)])
                for i in range(len(self.route))
            )
        return self.distance

    def route_fitness(self):
        if self.fitness == 0:
            self.fitness = 1 / self.route_distance()
        return self.fitness

def create_route(cities):
    return random.sample(cities, len(cities))

def initial_population(population_size, cities):
    return [create_route(cities) for _ in range(population_size)]

def rank_routes(population):
    scores = [(index, Fitness(route).route_fitness()) for index, route in enumerate(population)]
    return sorted(scores, key=operator.itemgetter(1), reverse=True)

def selection(ranked, elite_size):
    frame = pd.DataFrame(ranked, columns=["Index", "Fitness"])
    frame["cumulative"] = frame["Fitness"].cumsum()
    frame["percentage"] = 100 * frame["cumulative"] / frame["Fitness"].sum()
    selected = [ranked[i][0] for i in range(elite_size)]
    for _ in range(len(ranked) - elite_size):
        pick = 100 * random.random()
        for index, row in frame.iterrows():
            if pick <= row["percentage"]:
                selected.append(ranked[index][0])
                break
    return selected

def breed(parent1, parent2):
    start, end = sorted(random.sample(range(len(parent1)), 2))
    first_part = parent1[start:end]
    second_part = [city for city in parent2 if city not in first_part]
    return first_part + second_part

def breed_population(mating_pool, elite_size):
    children = mating_pool[:elite_size]
    pool = random.sample(mating_pool, len(mating_pool))
    for index in range(len(mating_pool) - elite_size):
        children.append(breed(pool[index], pool[-index - 1]))
    return children

def mutate(route, mutation_rate):
    route = route[:]
    for index in range(len(route)):
        if random.random() < mutation_rate:
            swap_index = random.randrange(len(route))
            route[index], route[swap_index] = route[swap_index], route[index]
    return route

def next_generation(population, elite_size, mutation_rate):
    ranked = rank_routes(population)
    selected_indices = selection(ranked, elite_size)
    mating_pool = [population[index] for index in selected_indices]
    children = breed_population(mating_pool, elite_size)
    return [mutate(route, mutation_rate) for route in children]

def genetic_algorithm(cities, population_size=100, elite_size=20, mutation_rate=0.01, generations=300):
    population = initial_population(population_size, cities)
    progress = [1 / rank_routes(population)[0][1]]
    for _ in range(generations):
        population = next_generation(population, elite_size, mutation_rate)
        progress.append(1 / rank_routes(population)[0][1])
    best_index = rank_routes(population)[0][0]
    return population[best_index], progress

def main():
    random.seed(7)
    cities = [City(random.randint(0, 200), random.randint(0, 200)) for _ in range(25)]
    best_route, progress = genetic_algorithm(cities)
    print("Best route:", best_route)
    print("Final distance:", round(Fitness(best_route).route_distance(), 3))
    plt.plot(progress)
    plt.ylabel("Distance")
    plt.xlabel("Generation")
    plt.title("Genetic Algorithm - Travelling Salesperson")
    plt.show()

if __name__ == "__main__":
    main()

"""Description: Defines City and Fitness classes and uses a genetic algorithm to find a shorter route through randomly generated cities."""
