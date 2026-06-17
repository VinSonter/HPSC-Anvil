#!/bin/bash

gcc pi.c -o pi -lm

# Check if compilation was successful
if [ $? -ne 0 ]; then
    echo "Compilation failed."
    exit 1
fi

# Initialize pi.txt and add column names with proper spacing
printf "%-5s %-20s %-20s\n" "N" "pi(N)" "Err(N)" > pi.txt

# Run the program for N = 1 to 100 and append the formatted output to pi.txt
for N in {1..100}
do
    # Call the pi program and capture the output
    output=$(./pi $N)
    # Use printf to format the output into columns
    printf "%-5d %-20.15f %-20.15f\n" $output >> pi.txt
done

echo "Execution completed. Results are saved in pi.txt."

