import numpy as np
import matplotlib.pyplot as plt
reproductive_rate = 6
juvenile_survival = 0.5
adult_survival = 0.6
A = np.array([
    [0,   0,   0,   0,   0,   reproductive_rate, reproductive_rate, reproductive_rate, 0],
    [juvenile_survival, 0,   0,   0,   0,   0,   0,   0,   0],
    [0,   adult_survival, 0,   0,   0,   0,   0,   0,   0],
    [0,   0,   adult_survival, 0,   0,   0,   0,   0,   0],
    [0,   0,   0,   adult_survival, 0,   0,   0,   0,   0],
    [0,   0,   0,   0,   adult_survival, 0,   0,   0,   0],
    [0,   0,   0,   0,   0,   adult_survival, 0,   0,   0],
    [0,   0,   0,   0,   0,   0,   adult_survival, 0,   0],
    [0,   0,   0,   0,   0,   0,   0,   0,   0]
])
n0 = np.array([100, 800, 500, 300, 200,0,0,0,0], dtype=float) #declare initial population
years = 100 #display years
pop_history = np.zeros((years + 1, len(n0))) #store population history
pop_history[0] = n0
for t in range(years):
    pop_history[t + 1] = A @ pop_history[t]
total_population = pop_history.sum(axis=1)
plt.figure(figsize=(9, 6))
plt.plot(range(years + 1), total_population, marker='o', linewidth=2, color='blue', label='Total Population')
plt.title("Population Projection Using Leslie Matrix")
plt.xlabel("Time (Years)")
plt.ylabel("Total Population (Individuals)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
print("Initial population by age group:", n0)
print(f"Final population by age group after {years} years:")
print(np.round(pop_history[-1], 2))
print(f"Total final population: {np.round(total_population[-1], 2)}")
