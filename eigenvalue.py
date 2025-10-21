import numpy as np
reproductive_rate = 7.90426861
juvenile_survival = 0.5
adult_survival = 0.5995
# Define your Leslie matrix (example)
A = np.array([
    [0,   0,   0,   0,   0,   reproductive_rate, reproductive_rate, reproductive_rate, 0],
    [juvenile_survival, 0,   0,   0,   0,   0,   0,   0,   0],
    [0,   adult_survival, 0,   0,   0,   0,   0,   0,   0],
    [0,   0,   adult_survival, 0,   0,   0,   0,   0,   0],
    [0,   0,   0,   adult_survival, 0,   0,   0,   0,   0],
    [0,   0,   0,   0,   adult_survival, 0,   0,   0,   0],
    [0,   0,   0,   0,   0,   adult_survival, 0,   0,   0],
    [0,   0,   0,   0,   0,   0,   adult_survival, 0,   0],
    [0,   0,   0,   0,   0,   0,   0,   adult_survival, 0]
])

# Compute eigenvalues
eigvals = np.linalg.eigvals(A)

# Find dominant eigenvalue (largest real part)
dominant = max(eigvals, key=lambda x: x.real)

# Print result
print("Dominant eigenvalue:", dominant.real)
