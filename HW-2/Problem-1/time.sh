#!/bin/bash

# Compile the program
gcc monte.c -o monte -lm

# File to save execution times
output_file="times.txt"

# Clear the file if it exists
: > "$output_file"

# Run the program for different values of N and record the execution time
for i in {1..30}; do
    N=$((2**i))

    # Use the shell's built-in time command and redirect stderr to stdout
    # then use awk to parse the real time from the output
    # Append the time to the output file along with the value of N
    { time ./monte $N; } 2>&1 | awk '/real/ {print '"$N"' " " $2}' >> "$output_file"
done

echo "Timing completed. Times saved to $output_file"

