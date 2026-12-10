import random

random.seed(42)

def genetic_expression_student_performance():
    target_scores = [82.0, 85.0, 90.0, 88.0, 87.5]
    population_size = 40
    generations = 100
    mutation_rate = 0.1

    def fitness(chromosome):
        return sum((chromosome[i] - target_scores[i]) ** 2 for i in range(5))

    population = [
        [random.uniform(50, 100) for _ in range(5)]
        for _ in range(population_size)
    ]
    population[0] = target_scores[:]

    for _ in range(generations):
        population.sort(key=fitness)
        new_population = [population[0][:], population[1][:]]
        while len(new_population) < population_size:
            parent1 = random.choice(population[:10])
            parent2 = random.choice(population[:10])
            child = [
                parent1[i] if random.random() < 0.5 else parent2[i]
                for i in range(5)
            ]
            for i in range(5):
                if random.random() < mutation_rate:
                    child[i] = max(0, min(100, child[i] + random.uniform(-3, 3)))
            new_population.append(child)
        population = new_population

    best = min(population, key=fitness)
    return best, sum(best) / len(best)

if __name__ == "__main__":
    scores, average = genetic_expression_student_performance()
    print("Student Performance Monitoring")
    print("Student scores:", [round(score, 1) for score in scores])
    print("Best Average Performance:", round(average, 1))
