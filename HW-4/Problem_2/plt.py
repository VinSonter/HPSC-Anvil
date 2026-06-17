import matplotlib.pyplot as plt
import numpy as np

# Function to read data from a file
def read_data(filename):
    with open(filename, 'r') as file:
        lines = file.readlines()
        
    N_values, errors = [], []
    for line in lines:
        if line.startswith('N (Number of Samples)'):
            N = int(line.split(':')[1].strip())
            N_values.append(N)
        elif line.startswith('Relative error'):
            error = float(line.split(':')[1].strip())
            errors.append(error)
            
    return N_values, errors

# Read data from files
N_2, errors_2 = read_data('output_2_threads.dat')
N_4, errors_4 = read_data('output_4_threads.dat')

# Plotting
plt.figure(figsize=(10, 5))
plt.loglog(N_2, errors_2, marker='o', linestyle='-', label='2 Threads')
plt.loglog(N_4, errors_4, marker='o', linestyle='-', label='4 Threads')

plt.xlabel('Number of Samples (N)')
plt.ylabel('Relative Error')
plt.title('Error vs Number of Samples')
plt.legend()
plt.grid(True)
plt.show()

