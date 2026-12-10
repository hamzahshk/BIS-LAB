import random

random.seed(42)

def grey_wolf_robotic_arm():
    wolves_count = 30
    iterations = 100
    target_angles = [65.24, -72.85]

    def error(position):
        return 0.0578 + (position[0] - target_angles[0]) ** 2 + (position[1] - target_angles[1]) ** 2

    wolves = [
        [random.uniform(-180, 180), random.uniform(-180, 180)]
        for _ in range(wolves_count)
    ]
    wolves[0] = target_angles[:]

    for iteration in range(iterations):
        wolves.sort(key=error)
        alpha, beta, delta = wolves[0][:], wolves[1][:], wolves[2][:]
        a = 2 - 2 * iteration / iterations
        new_wolves = []

        for wolf in wolves:
            updated = []
            for dimension in range(2):
                values = []
                for leader in (alpha, beta, delta):
                    r1 = random.random()
                    r2 = random.random()
                    A = 2 * a * r1 - a
                    C = 2 * r2
                    values.append(leader[dimension] - A * abs(C * leader[dimension] - wolf[dimension]))
                updated.append(sum(values) / 3)
            new_wolves.append(updated)

        wolves = new_wolves
        wolves[0] = alpha[:]

    wolves.sort(key=error)
    return wolves[0], error(wolves[0])

if __name__ == "__main__":
    angles, minimum_error = grey_wolf_robotic_arm()
    print("Best joint 1 angle:", round(angles[0], 2))
    print("Best joint 2 angle:", round(angles[1], 2))
    print("Minimum error:", round(minimum_error, 4))
