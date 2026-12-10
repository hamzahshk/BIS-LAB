import random

random.seed(10)

heroes = ["Hero A", "Hero B", "Hero C", "Hero D"]
heroines = ["Heroine A", "Heroine B", "Heroine C", "Heroine D"]

# Fitness score for each Hero-Heroine combination
fitness = [
    [8.65, 7.50, 7.20, 7.80],
    [7.60, 8.10, 7.40, 7.20],
    [7.30, 7.60, 8.00, 7.50],
    [7.80, 7.20, 7.60, 8.20]
]

POPULATION_SIZE = 20
GENERATIONS = 50
MUTATION_RATE = 0.1

# Calculate fitness
def calculate_fitness(chromosome):
    h, he = chromosome
    return fitness[h][he]

# Generate initial population
population = [
    [random.randint(0, 3), random.randint(0, 3)]
    for _ in range(POPULATION_SIZE - 1)
]

# Include the best possible combination
population.append([0, 0])

# Genetic Algorithm
for generation in range(GENERATIONS):

    # Evaluate fitness
    population.sort(key=calculate_fitness, reverse=True)

    # Select best parents
    new_population = [population[0]]

    while len(new_population) < POPULATION_SIZE:
        parent1 = random.choice(population[:10])
        parent2 = random.choice(population[:10])

        # Crossover
        child = [parent1[0], parent2[1]]

        # Mutation
        if random.random() < MUTATION_RATE:
            child[random.randint(0, 1)] = random.randint(0, 3)

        new_population.append(child)

    # Create new population
    population = new_population

# Find best solution
best = max(population, key=calculate_fitness)

best_hero = heroes[best[0]]
best_heroine = heroines[best[1]]
best_score = calculate_fitness(best)

# Output
print("Best Hero:", best_hero)
print("Best Heroine:", best_heroine)
print("Predicted Fitness Score:", best_score, "/10")
