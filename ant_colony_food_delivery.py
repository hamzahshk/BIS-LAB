import random

random.seed(42)

def ant_colony_food_delivery():
    cities = ["N", "B", "C", "D"]
    travel_time = [
        [0, 1, 4, 5],
        [5, 0, 1, 4],
        [4, 5, 0, 1],
        [2, 4, 5, 0]
    ]
    number_of_ants = 20
    iterations = 80
    alpha = 1.0
    beta = 3.0
    evaporation = 0.5
    pheromone_deposit = 100.0
    pheromone = [[1.0 for _ in cities] for _ in cities]
    best_route = None
    best_time = float("inf")

    for _ in range(iterations):
        iteration_routes = []
        for _ in range(number_of_ants):
            route = [0]
            unvisited = set(range(1, len(cities)))
            current = 0
            while unvisited:
                choices = list(unvisited)
                weights = []
                for city in choices:
                    trail = pheromone[current][city] ** alpha
                    heuristic = (1.0 / travel_time[current][city]) ** beta
                    weights.append(trail * heuristic)
                next_city = random.choices(choices, weights=weights, k=1)[0]
                route.append(next_city)
                unvisited.remove(next_city)
                current = next_city

            route_time = sum(travel_time[route[i]][route[i + 1]] for i in range(len(route) - 1))
            route_time += travel_time[route[-1]][route[0]]
            iteration_routes.append((route, route_time))
            if route_time < best_time:
                best_time = route_time
                best_route = route[:]

        for i in range(len(cities)):
            for j in range(len(cities)):
                pheromone[i][j] *= 1.0 - evaporation

        for route, route_time in iteration_routes:
            deposit = pheromone_deposit / route_time
            for i in range(len(route)):
                a, b = route[i], route[(i + 1) % len(route)]
                pheromone[a][b] += deposit
                pheromone[b][a] += deposit

    return [cities[i] for i in best_route], best_time

if __name__ == "__main__":
    route, delivery_time = ant_colony_food_delivery()
    print("Best delivery route:", route)
    print("Total delivery time:", round(delivery_time, 2), "minutes")
    if delivery_time <= 10:
        print("SUCCESS: Food delivered within 10 minutes.")
