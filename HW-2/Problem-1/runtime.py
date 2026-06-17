import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import linregress

# Data from times.txt
N_values = [2**i for i in range(1, 31)]  # N = 2^i for i = 1 to 30
times_str = [
    "0m0.056s", "0m0.002s", "0m0.002s", "0m0.001s", "0m0.001s", "0m0.001s",
    "0m0.001s", "0m0.001s", "0m0.001s", "0m0.001s", "0m0.001s", "0m0.001s",
    "0m0.001s", "0m0.001s", "0m0.001s", "0m0.002s", "0m0.002s", "0m0.003s",
    "0m0.005s", "0m0.008s", "0m0.015s", "0m0.029s", "0m0.056s", "0m0.112s",
    "0m0.222s", "0m0.443s", "0m0.886s", "0m1.773s", "0m3.534s", "0m7.079s"
]

# Convert time strings to seconds
times_seconds = []
for t_str in times_str:
    minutes, seconds = map(float, t_str[:-1].split('m'))
    times_seconds.append(60 * minutes + seconds)

# Plotting runtime vs. N
plt.figure(figsize=(10, 6))
plt.loglog(N_values, times_seconds, marker='o', linestyle='-', color='blue')
plt.title('Program Runtime vs. N (Log-Log Scale)')
plt.xlabel('N')
plt.ylabel('Runtime (seconds)')
plt.grid(True, which="both", ls="--")
plt.show()

# Linear regression on log-transformed data
log_N = np.log(N_values)
log_times = np.log(times_seconds)
slope, intercept, _, _, _ = linregress(log_N, log_times)

# Estimating the runtime for N = 2^32 using the regression model
log_N_32 = np.log(2**32)
estimated_log_time_32 = slope * log_N_32 + intercept
estimated_time_32 = np.exp(estimated_log_time_32)

print(f"Estimated runtime for N = 2^32: {estimated_time_32} seconds")

