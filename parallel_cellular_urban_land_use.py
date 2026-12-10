import random

random.seed(42)

def parallel_cellular_urban_land_use():
    size = 12
    states = ["R", "C", "I", "P", "F"]
    grid = [[random.choice(states) for _ in range(size)] for _ in range(size)]

    for _ in range(20):
        new_grid = [row[:] for row in grid]
        for r in range(size):
            for c in range(size):
                counts = {state: 0 for state in states}
                for dr in (-1, 0, 1):
                    for dc in (-1, 0, 1):
                        nr, nc = r + dr, c + dc
                        if (dr != 0 or dc != 0) and 0 <= nr < size and 0 <= nc < size:
                            counts[grid[nr][nc]] += 1
                preferred = max(counts, key=counts.get)
                new_grid[r][c] = preferred if counts[preferred] >= 4 else grid[r][c]
        grid = new_grid

    print("Optimization Completed")
    print("Urban land use map:")
    for row in grid:
        print(" ".join(row))

if __name__ == "__main__":
    parallel_cellular_urban_land_use()
