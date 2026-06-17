import matplotlib.pyplot as plt
import numpy as np

# Assuming the structure of each data file is similar and contains N vs runtime data
# Load the data from each run
runs = 10
N_values = []
run_times = []

# Load and process each file
for i in range(1, runs + 1):
    filename = f'/Users/vinayaksonter/Desktop/work/dsc520_01_spr24_vsonter/HW_2/data_runs/data_run_{i}.txt'
    data = np.loadtxt(filename)
    if i == 1:  # Assume all N values are the same for each run, so only need to load once
        N_values = data[:, 0]
    run_times.append(data[:, 1])

# Convert list of arrays into a single 2D array for easier plotting
run_times = np.array(run_times)

# Plotting
plt.figure(figsize=(12, 8))
for i in range(runs):
    plt.loglog(N_values, run_times[i], label=f'Trial {i+1}')

plt.title('Program Runtime vs. N for 10 Trials (Log-Log Scale)')
plt.xlabel('N')
plt.ylabel('Runtime (seconds)')
plt.legend()
plt.grid(True, which="both", ls="--")
plt.show()

