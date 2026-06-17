#!/bin/bash

# Compile the C program
gcc -o money money.c 

# Ensure money.txt is empty or doesn't exist before starting
rm -f money.txt

# Loop from 1 to 10, automatically providing the year as input to your C program
for N in {1..10}; do
    echo "$N" | ./money | awk -v year="$N" '{print year, $NF}' >> money.txt
done

# No need to create an outfield.txt file because money.txt will now contain two columns as required.
# The first column is the year, and the second column is the amount of money.

# Clean up the created executable after use
rm money

