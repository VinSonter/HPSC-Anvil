import matplotlib.pyplot as plt
import numpy as np
import re

# Function to parse the weak scaling data from the file
def parse_weak_scaling(file_path):
    # Regular expression to extract numbers from each line
    pattern = re.compile(r'N \(Number of Samples\): (\d+), Threads: (\d+), Integral: .+, Time: ([\d.]+) s')
    
    # Initialize lists to hold the number of threads and their corresponding times
    threads = []
    times = []
    
    # Open the file and read line by line
    with open(file_path, 'r') as file:
        for line in file:
            match = pattern.match(line)
            if match:
                # Extract the number of threads and time, convert them to int and float respectively
                num_threads = int(match.group(2))
                time = float(match.group(3))
                
                # Append data to the lists
                threads.append(num_threads)
                times.append(time)
                
    # Convert lists to numpy arrays
    threads = np.array(threads)
    times = np.array(times)
    
    # Sort the data based on the number of threads
    sorted_indices = np.argsort(threads)
    threads = threads[sorted_indices]
    times = times[sorted_indices]
    
    return threads, times

# Path to the weak scaling data file
file_path_weak = '/Users/vinayaksonter/Desktop/work/dsc520_01_spr24_vsonter/HW-4/Problem_3/weak_scale.dat'  # Make sure to replace this with the actual file path

# Parse the weak scaling data
threads_weak, times_weak = parse_weak_scaling(file_path_weak)

# Calculate the efficiency for weak scaling
# Efficiency is the time for 1 thread (assumed to be the first in the array) divided by the time for P threads
# Here we're assuming the first entry is the time for 1 thread. Adjust as necessary.
efficiency_weak = times_weak[0] / times_weak

# Plot the efficiency for weak scaling
plt.plot(threads_weak, efficiency_weak, 'o-', color='red')
plt.xlabel('Number of Threads (P)')
plt.ylabel('Efficiency (T1/TP)')
plt.title('Weak Scaling Efficiency')
plt.xscale('log')
plt.yscale('log')
plt.grid(True)
plt.show()

