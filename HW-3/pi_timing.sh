#!/bin/bash
gcc -o monte_carlo_pi monte_carlo_pi.c -lm
TIMEFORMAT=%R
echo "trials started"
j=0
while [[ j -le 9 ]]    # Outer loop just runs the same code 10 times
do
    echo "trial"$j
    truncate -s 0 pi_timing$j.txt # Clearing the content of the file
    #Loop through different values of k (2, 3, 4, 5, 6, 7, 8)

    i=2
    while [[ $i -le 8 ]] 
    do
    # Capture timing information and program output in a variable
    output=$( { time ./monte_carlo_pi $i; } 2>&1 )
    echo "$output" | tee -a pi_timing$j.txt

    ((i = i + 1))
    done
((j = j + 1))
done
echo "trials ended"
