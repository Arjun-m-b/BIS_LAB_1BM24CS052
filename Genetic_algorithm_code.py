import random
import numpy as np

CITIES = {}
num_cities = int(input("Enter the number of cities: "))
for _ in range(num_cities):
    name = input("Enter city name (e.g., A): ").strip()
    x = float(input(f"Enter X coordinate for {name}: "))
    y = float(input(f"Enter Y coordinate for {name}: "))
    CITIES[name] = (x, y)

CITY_LIST = list(CITIES.keys())

def calculate_distance(tour):
    distance = 0
    for i in range(len(tour)):
        city1 = CITIES[tour[i]]
        city2 = CITIES[tour[(i + 1) % len(tour)]]
        distance += np.sqrt((city1[0] - city2[0])**2 + (city1[1] - city2[1])**2)
    return distance

def create_tour():
    tour = CITY_LIST.copy()
    random.shuffle(tour)
    return tour

def ordered_crossover(parent1, parent2):
    size = len(parent1)
    start, end = sorted(random.sample(range(size), 2))

    child = [None] * size
    child[start:end] = parent1[start:end]

    p2_pointer = 0
    for i in range(size):
        if child[i] is None:
            while parent2[p2_pointer] in child:
                p2_pointer += 1
            child[i] = parent2[p2_pointer]
    return child

def mutate(tour, mutation_rate=0.1):
    if random.random() < mutation_rate:
        idx1, idx2 = random.sample(range(len(tour)), 2)
        tour[idx1], tour[idx2] = tour[idx2], tour[idx1]
    return tour

def genetic_algorithm(pop_size=20, generations=50, mutation_rate=0.15):
    population = [create_tour() for _ in range(pop_size)]

    best_tour = None
    min_distance = float('inf')

    for gen in range(generations):
        population = sorted(population, key=calculate_distance)
        current_best_dist = calculate_distance(population[0])

        if current_best_dist < min_distance:
            min_distance = current_best_dist
            best_tour = population[0]

        next_generation = population[:2]

        while len(next_generation) < pop_size:
            parent1 = min(random.sample(population, 3), key=calculate_distance)
            parent2 = min(random.sample(population, 3), key=calculate_distance)

            child = ordered_crossover(parent1, parent2)
            child = mutate(child, mutation_rate)
            next_generation.append(child)

        population = next_generation

    return best_tour, min_distance

best_route, lowest_dist = genetic_algorithm()
print(f"Optimal Route Found: {' -> '.join(best_route)} -> {best_route[0]}")
print(f"Minimum Distance: {lowest_dist:.2f} units")