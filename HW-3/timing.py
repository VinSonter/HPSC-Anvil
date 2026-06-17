import numpy as np
import matplotlib.pyplot as plt

num_trials = 7
# Read data from the file
mean_ab_err = np.zeros(7)  # Initialize to zero
mean_time = np.zeros(7)

for j in range(num_trials):
    with open(f"pi_timing{j}.txt", 'r') as file:
        lines = file.readlines()

    # Extract x and y values from each pair of lines
    ab_error_values = []
    timing_values = []

    for i in range(0, len(lines), 2):
        line_parts = lines[i].split()
        if len(line_parts) >= 2:  # Ensure there are at least two values in the line
            ab_error = float(line_parts[1])
            timing = float(lines[i + 1].strip())
            ab_error_values.append(ab_error)
            timing_values.append(timing)
            
    # Ensure you accumulate arrays of the same length
    if len(ab_error_values) == len(mean_ab_err) and len(timing_values) == len(mean_time):
        mean_ab_err += np.array(ab_error_values)
        mean_time += np.array(timing_values)

# Divide by number of trials to get the mean.
mean_ab_err = mean_ab_err / num_trials  
mean_time = mean_time / num_trials 

plt.loglog(mean_time, mean_ab_err, marker='o', linestyle='-', color='b')
plt.xlabel('Runtime')
plt.ylabel('Mean Absolute Error')
plt.title('Mean Absolute Error vs Runtime (Log-Log Plot)')
plt.grid(True)
plt.show()

