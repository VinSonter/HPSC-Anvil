import matplotlib.pyplot as plt
import numpy as np

# Path to the money.txt file
file_path = 'money.txt'

# Initialize lists to store the data
N = []
A = []

# Load the data from money.txt
with open(file_path, 'r') as file:
    for line in file:
        # Split each line into N and A, assuming they are separated by a space
        year, amount = line.split()
        N.append(int(year))
        A.append(float(amount))

# Convert lists to numpy arrays for better handling
N = np.array(N)
A = np.array(A)

# Plotting A vs N
plt.figure(figsize=(10, 6))
plt.plot(N, A, marker='o', linestyle='-', color='blue')
plt.title('Amount After N Years vs. Number of Years')
plt.xlabel('Number of Years (N)')
plt.ylabel('Amount ($)')
plt.grid(True)
plt.show()

