#!/bin/bash

# Compile the C program
gcc monte.c -o monte -lm

# Check if compilation was successful
if [ $? -ne 0 ]; then
    echo "Compilation failed."
    exit 1
fi

# Directory for data
mkdir -p data_runs

# Repeat the experiment 10 times
for run in {1..10}; do
    echo "Starting run $run..."
    # File to save current run data
    data_file="data_runs/data_run_${run}.txt"
    # Remove the existing data file for this run if it exists
    rm -f $data_file
    # Loop over i=1 to 30 and compute 2^i for each i, and run the program
    for i in {1..30}; do
        N=$((2**i))
        # Run the program with N and save output to the data file for this run
        ./monte $N >> $data_file
    done
    echo "Run $run complete."
done

echo "All runs complete."

