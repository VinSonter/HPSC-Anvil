import numpy as np
import matplotlib.pyplot as plt

num_trials = 7
for j in range(0, num_trials):
    N, err = np.loadtxt(f"monte_pi_run{j}.dat", unpack=True)
    plt.loglog(N, err, marker="o", lw=0, label=f'Trial {j+1}')
    
# Calculating the avg_error
avg_err = np.zeros(len(N))  # Ensure avg_err matches the length of N
for j in range(num_trials):
    _, err_tmp = np.loadtxt(f"monte_pi_run{j}.dat", unpack=True)
    avg_err += err_tmp  # Add the contribution from each trial
avg_err = avg_err / num_trials    # Divide by number of trials to get the average.

plt.loglog(N, avg_err, marker="*", lw=2, label='Averaged Error Estimate')

# A rough estimate of the slope by using the two data points in the middle of our array
A = (np.log10(avg_err[3]) - np.log10(avg_err[2])) / (np.log10(N[3]) - np.log10(N[2]))

print(f"Estimated slope A={A}")

# Let's see how well this estimate matches over the full range of N
error_model = N**A
plt.loglog(N, error_model, 'r', label=f'$N^{{{A:.2f}}}$')

plt.legend(loc='best')
plt.xlabel("N")
plt.ylabel("Absolute Error|π−πN|")

plt.show()  # This line is crucial for displaying the plot in non-interactive environments.

