import matplotlib.pyplot as plt
import numpy as np

# Path to the output file
output_file = 'monte_results.dat'

# Initialize lists to hold the data
N_values = []
errors = []

# Read the data from the file
with open(output_file, 'r') as file:
    for line in file:
        if line.startswith('N'):
            # Extract the number of samples
            N = int(line.split(':')[1].strip())
            N_values.append(N)
        elif line.startswith('Relative error'):
            # Extract the relative error
            error = float(line.split(':')[1].strip())
            errors.append(error)

# Convert lists to numpy arrays for better handling in plotting
N_values = np.array(N_values)
errors = np.array(errors)

# Plotting
plt.figure(figsize=(10, 5))
plt.loglog(N_values, errors, marker='o', linestyle='-')
plt.xlabel('Number of Samples (N)')
plt.ylabel('Relative Error')
plt.title('Relative Error vs. Number of Samples')
plt.grid(True)
plt.show()

