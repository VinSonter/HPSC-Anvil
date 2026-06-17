import matplotlib.pyplot as plt
import numpy as np

# Load the original error data (part c) from results.txt
part_c_data = np.loadtxt('/Users/vinayaksonter/Desktop/work/dsc520_01_spr24_vsonter/HW_2/results.txt', skiprows=1)
N_c_values = part_c_data[:, 0]
E_N_values = part_c_data[:, 1]

# Load the trial runtimes data (parts d and e)
runs = 10
trial_runtimes = np.zeros((runs, len(N_c_values)))  # Assuming same N values for all runs

for i in range(1, runs + 1):
    filename = f'/Users/vinayaksonter/Desktop/work/dsc520_01_spr24_vsonter/HW_2/data_runs/data_run_{i}.txt'
    trial_data = np.loadtxt(filename)
    trial_runtimes[i-1, :] = trial_data[:, 1]

# Calculate the mean errors across all 10 trials
mean_errors = np.mean(trial_runtimes, axis=0)

# Fit line calculation (using the slope A from the provided graph)
A = -0.61  # Slope from the provided graph
k = mean_errors[0] / (N_c_values[0] ** A)  # Calculate the proportionality constant k using N_c_values
fit_line = k * N_c_values**A

# Now create the plot including all 10 trials
plt.figure(figsize=(14, 8))

# Plot the original error data (E(N)) from part c
plt.loglog(N_c_values, E_N_values, 'o-', color='blue', label='Part c: Original E(N)')

# Plot all 10 trial runtimes
for i in range(runs):
    plt.loglog(N_c_values, trial_runtimes[i], 'o-', alpha=0.3, label=f'Trial {i+1}')

# Plot the mean error
plt.loglog(N_c_values, mean_errors, 'r^-', label='Mean Error across Trials')

# Plot the fit line for the mean error
plt.loglog(N_c_values, fit_line, 'r--', label=f'Fit (A={A})')

# Final plot decorations
plt.xlabel('N')
plt.ylabel('Mean Error ⟨E(N)⟩ / Runtime')
plt.title('Runtime Analysis with All Trials and Mean Error Fit')
plt.legend()
plt.grid(True, which="both", ls="--")

# Show the final plot
plt.show()

