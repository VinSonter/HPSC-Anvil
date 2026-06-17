#!/bin/bash

# Compile the program
gcc -Wall -fopenmp -o monte_carlo monte_carlo.c -lm

# Clear any previous data files
> output_2_threads.dat
> output_4_threads.dat


# Run simulations from 10^2 to 10^11 for 2 threads
for i in {2..11}; do
    N=$((10**i))
    OMP_NUM_THREADS=2 ./monte_carlo $N >> output_2_threads.dat
done

# Run simulations from 10^2 to 10^11 for 4 threads
for i in {2..11}; do
    N=$((10**i))
    OMP_NUM_THREADS=4 ./monte_carlo $N >> output_4_threads.dat
done


