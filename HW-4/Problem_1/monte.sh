#!/bin/bash

# Compile the Monte Carlo program
gcc -Wall -o monte monte.c -lm

# Output file name
output_file="monte_results.dat"

# Remove the existing output file if it exists
if [ -e "$output_file" ]; then
    rm "$output_file"
fi

# Define a range of exponent values for which to run the simulation
for i in {2..10}; do
    N=$((10**i))
    echo "Running simulation with N = $N"
    ./monte $N >> "$output_file"
done

echo "Simulations completed. Results written to $output_file"

