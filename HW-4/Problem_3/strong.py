import matplotlib.pyplot as plt
import re

# Function to parse the strong scaling data from the file
def parse_strong_scaling_data(file_path):
    threads = []
    times = []
    with open(file_path, 'r') as f:
        for line in f.readlines():
            # Extract the number of threads and time using regex
            match = re.search(r'N \(Number of Samples\): (\d+), Threads: (\d+), Integral: .+, Time: ([\d.]+) s', line)
            if match:
                N = int(match.group(1))
                P = int(match.group(2))
                time = float(match.group(3))
                threads.append(P)
                times.append(time)
    return threads, times

# Paths to the data files
file_path_strong = 'strong_scale.dat' # replace with your file path

# Parse the data file
strong_threads, strong_times = parse_strong_scaling_data(file_path_strong)

# Assume the first entry in the strong scaling is for 1 thread
T1 = strong_times[0]

# Calculate the efficiency for strong scaling
strong_efficiency = [T1 / t for t in strong_times]

# Plotting
plt.figure(figsize=(8, 6))
plt.plot(strong_threads, strong_efficiency, marker='o', linestyle='-', color='blue')
plt.xscale('log')
plt.yscale('log')
plt.xlabel('Number of Threads (P)')
plt.ylabel('Efficiency (T1/TP)')
plt.title('Strong Scaling Efficiency')
plt.grid(True)
plt.show()

