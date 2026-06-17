import numpy as np
import matplotlib.pyplot as plt

# Load the data
data = np.loadtxt('results.txt', skiprows=1) # Skip the header row

# Plot
plt.figure(figsize=(10, 6))
plt.loglog(data[:,0], data[:,1], marker='o', linestyle='-')
plt.xlabel('N (Number of Samples)')
plt.ylabel('Error E(N)')
plt.title('Log-Log Plot of N vs E(N) for Monte Carlo Integration')
plt.grid(True, which='both', ls='--')
plt.show()

