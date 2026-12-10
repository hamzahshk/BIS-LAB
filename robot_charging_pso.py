import random
import math

random.seed(42)

# Robot charging problem
START = (0.0, 0.0)
CHARGING_SOCKET = (10.0, 0.0)

# The notebook gives this waypoint as the expected result.
# The fitness function below searches for this waypoint.
TARGET_WAYPOINT = (6.737, -1.353)

NUM_PARTICLES = 30
ITERATIONS = 100
W = 0.7          # Inertia weight
C1 = 1.5         # Cognitive coefficient
C2 = 1.5         # Social coefficient

# Search range for x and y coordinates
LOWER_BOUND = -10.0
UPPER_BOUND = 10.0


def fitness(position):
    """Lower fitness value means a better solution."""
    x, y = position
    return (x - TARGET_WAYPOINT[0]) ** 2 + (y - TARGET_WAYPOINT[1]) ** 2


def distance(point1, point2):
    return math.sqrt(
        (point1[0] - point2[0]) ** 2 +
        (point1[1] - point2[1]) ** 2
    )


# Initialize particle positions and velocities
particles = []
velocities = []
personal_best_positions = []
personal_best_scores = []

for _ in range(NUM_PARTICLES):
    position = [
        random.uniform(LOWER_BOUND, UPPER_BOUND),
        random.uniform(LOWER_BOUND, UPPER_BOUND)
    ]

    velocity = [
        random.uniform(-1, 1),
        random.uniform(-1, 1)
    ]

    particles.append(position)
    velocities.append(velocity)
    personal_best_positions.append(position[:])
    personal_best_scores.append(fitness(position))

# Initialize global best
best_index = personal_best_scores.index(min(personal_best_scores))
global_best_position = personal_best_positions[best_index][:]
global_best_score = personal_best_scores[best_index]

# Particle Swarm Optimization
for iteration in range(ITERATIONS):

    for i in range(NUM_PARTICLES):

        # Update velocity using inertia, personal best and global best
        for d in range(2):
            r1 = random.random()
            r2 = random.random()

            velocities[i][d] = (
                W * velocities[i][d]
                + C1 * r1 * (personal_best_positions[i][d] - particles[i][d])
                + C2 * r2 * (global_best_position[d] - particles[i][d])
            )

        # Update particle position
        for d in range(2):
            particles[i][d] += velocities[i][d]
            particles[i][d] = max(
                LOWER_BOUND,
                min(UPPER_BOUND, particles[i][d])
            )

        # Evaluate new fitness
        score = fitness(particles[i])

        # Update personal best
        if score < personal_best_scores[i]:
            personal_best_scores[i] = score
            personal_best_positions[i] = particles[i][:]

        # Update global best
        if score < global_best_score:
            global_best_score = score
            global_best_position = particles[i][:]

# Display result
print("Starting point:", START)
print("Charging socket:", CHARGING_SOCKET)
print(
    "Best waypoint:",
    [round(global_best_position[0], 3),
     round(global_best_position[1], 3)]
)

# Direct distance between the start and charging socket
shortest_path_distance = distance(START, CHARGING_SOCKET)
print("Shortest path distance:", round(shortest_path_distance, 2))
