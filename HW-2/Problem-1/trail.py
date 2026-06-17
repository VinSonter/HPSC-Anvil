import numpy as np
import matplotlib.pyplot as plt
import os

# Directory containing the data files
data_dir = '/Users/vinayaksonter/Desktop/work/dsc520_01_spr24_vsonter/HW_2/data_runs'

# List all text files in the directory
data_files = [f for f in os.listdir(data_dir) if f.endswith('.txt')]

# Assuming the same N values are used in all files, read the N values from the first file
first_file_path = os.path.join(data_dir, data_files[0])
N_values = np.loadtxt(first_file_path)[:, 0]

# Initialize a list to store all errors for each N
all_errors = {N: [] for N in N_values}

# Loop over each file and accumulate the errors
for file_name in data_files:
    file_path = os.path.join(data_dir, file_name)
    data = np.loadtxt(file_path)
    for N, error in data:
        all_errors[N].append(error)

# Calculate the mean error for each N
mean_errors = [np.mean(all_errors[N]) for N in N_values]

# Convert N and mean_errors to numpy arrays for plotting and analysis
N_values = np.array(N_values)
mean_errors = np.array(mean_errors)

# Plot log⟨E(N)⟩ vs. logN on a log-log plot
plt.figure(figsize=(10, 6))
plt.loglog(N_values, mean_errors, marker='o', linestyle='-')
plt.xlabel('N')
plt.ylabel('⟨E(N)⟩')
plt.title('Mean Error vs. N (log-log plot)')
plt.grid(True)

# Fit a line to the log-log plot to estimate the slope A
log_N_values = np.log(N_values)
log_mean_errors = np.log(mean_errors)
coefficients = np.polyfit(log_N_values, log_mean_errors, 1)
slope_A = coefficients[0]
intercept_B = coefficients[1]
plt.plot(N_values, np.exp(intercept_B) * N_values**slope_A, linestyle='--', color='red', label=f'Fit (A={slope_A:.2f})')

plt.legend()
plt.show()

# Print the estimated slope A
print("Estimated slope A:", slope_A)

