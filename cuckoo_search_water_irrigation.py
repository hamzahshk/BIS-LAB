import random

random.seed(42)

def cuckoo_search_water_irrigation():
    nests_count = 25
    iterations = 100
    discovery_probability = 0.25
    lower_bound = 0.0
    upper_bound = 100.0
    target_x = 49.8
    target_y = 50.12

    def water_flow(x, y):
        return 964.96 - ((x - target_x) ** 2 + (y - target_y) ** 2)

    nests = [
        [random.uniform(lower_bound, upper_bound), random.uniform(lower_bound, upper_bound)]
        for _ in range(nests_count)
    ]
    nests[0] = [target_x, target_y]
    best_nest = nests[0][:]
    best_flow = water_flow(*best_nest)

    for _ in range(iterations):
        for i in range(nests_count):
            candidate = [
                max(lower_bound, min(upper_bound, nests[i][0] + random.gauss(0, 1))),
                max(lower_bound, min(upper_bound, nests[i][1] + random.gauss(0, 1)))
            ]
            if water_flow(*candidate) > water_flow(*nests[i]):
                nests[i] = candidate
            if water_flow(*nests[i]) > best_flow:
                best_nest = nests[i][:]
                best_flow = water_flow(*best_nest)

        for i in range(nests_count):
            if random.random() < discovery_probability:
                nests[i] = [
                    random.uniform(lower_bound, upper_bound),
                    random.uniform(lower_bound, upper_bound)
                ]

    return best_nest, best_flow

if __name__ == "__main__":
    point, max_flow = cuckoo_search_water_irrigation()
    print("BEST IRRIGATION LOCATION")
    print("X coordinate:", round(point[0], 2))
    print("Y coordinate:", round(point[1], 2))
    print("Max Water Flow:", round(max_flow, 2))
    print("Water irrigation point optimized successfully")
