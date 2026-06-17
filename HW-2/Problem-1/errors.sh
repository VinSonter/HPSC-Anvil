#!/bin/bash

# Compile the Monte Carlo program
gcc monte.c -o monte -lm

# Create or clear the file to store the results
echo "N E(N)" > results.txt

# Run the program for N = 2^i, i=1 to 30, and append the output to the results file
for i in {1..30}; do
  N=$((2**i))
  ./monte $N >> results.txt
done

# Now, results.txt contains the data needed for the plot

