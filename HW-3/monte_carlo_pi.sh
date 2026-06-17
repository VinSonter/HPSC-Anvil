#!/bin/bash

gcc -o monte_carlo_pi  monte_carlo_pi.c -lm
echo "trials started"
j=0
while [[ j -le 9 ]]    # Outer loop just runs the same code 10 times
do
    echo "trial"$j
    truncate -s 0 monte_pi_run$j.dat # Clearing the content of the file
    #Loop through different values of k (2, 3, 4, 5, 6, 7, 8)
    i=2
    while [[ i -le 8 ]] 
    do  
        ./monte_carlo_pi $i >> monte_pi_run$j.dat   # Save to a file with $j in the name
        ((i = i + 1))
    done
    ((j = j + 1))
done
echo "trials ended"

