import numpy as np

a = np.array([0.00156, 0.00194, 0.00482])
b = np.array([7.92, 7.85, 7.97])
c = np.array([561, 310, 78])

P_min = np.array([10.0, 10.0, 10.0])
P_max = np.array([85.0, 80.0, 70.0])

DEMAND = 150.0

def cost_function(P):
    fuel_cost = np.sum(a * (P**2) + b * P + c)
    power_mismatch = abs(DEMAND - np.sum(P))
    penalty = 10000 * (power_mismatch ** 2)
    return fuel_cost + penalty

num_particles = 30
num_dimensions = 3
max_iterations = 100

w = 0.7
c1 = 1.5
c2 = 1.5

positions = np.random.uniform(low=P_min, high=P_max, size=(num_particles, num_dimensions))
velocities = np.zeros((num_particles, num_dimensions))

pbest_positions = positions.copy()
pbest_costs = np.array([cost_function(p) for p in positions])

gbest_index = np.argmin(pbest_costs)
gbest_position = pbest_positions[gbest_index].copy()
gbest_cost = pbest_costs[gbest_index]

for iteration in range(max_iterations):
    for i in range(num_particles):
        r1, r2 = np.random.rand(num_dimensions), np.random.rand(num_dimensions)
        velocities[i] = (w * velocities[i] +
                         c1 * r1 * (pbest_positions[i] - positions[i]) +
                         c2 * r2 * (gbest_position - positions[i]))

        positions[i] += velocities[i]
        positions[i] = np.clip(positions[i], P_min, P_max)

        current_cost = cost_function(positions[i])

        if current_cost < pbest_costs[i]:
            pbest_costs[i] = current_cost
            pbest_positions[i] = positions[i].copy()

            if current_cost < gbest_cost:
                gbest_cost = current_cost
                gbest_position = positions[i].copy()

print("=== PSO Economic Dispatch Results ===")
for idx, power in enumerate(gbest_position):
    print(f"Generator {idx+1} Output: {power:.2f} MW (Limits: {P_min[idx]}-{P_max[idx]} MW)")
print(f"Total Generation: {sum(gbest_position):.2f} MW (Target: {DEMAND} MW)")
print(f"Minimum Total Cost: ${gbest_cost:.2f}/hr")