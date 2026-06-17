import matplotlib.pyplot as plt
import numpy as np
from math import pi

# Assume N, pi(N), and Err(N) are loaded from "pi.txt" file (here simulated)
N = np.arange(1, 101)
pi_N = 4 * np.array([(-1)**k / (2*k + 1) for k in range(100)]).cumsum()
err_N = np.abs(pi_N - pi)

# Set up the figure and subplots
plt.figure(figsize=(14, 7))

# Subplot for Err(N) vs N (Figure 1)
plt.subplot(1, 2, 1)
plt.plot(N, err_N, 'r-', label='Error')
plt.xlabel('N')
plt.ylabel('Err(N)')
plt.title('Figure 1: Err(N) vs N')
plt.grid(True)
plt.legend()

# Subplot for π(N) vs N (Figure 2)
plt.subplot(1, 2, 2)
plt.plot(N, pi_N, 'b-', label='Approximation of π')
plt.xlabel('N')
plt.ylabel('π(N)')
plt.title('Figure 2: π(N) vs N')
plt.grid(True)
plt.legend()

# Show the combined figure with both subplots
plt.tight_layout()
plt.show()

