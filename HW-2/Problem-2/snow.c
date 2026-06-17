#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <time.h>

int main() {
    srand(time(NULL)); // Initialize random number generator

    int N = 100000000;
    int i = 0;
    double Total_snowfall = 0;
    double average_snowfall = 0;

    for (i = 0; i < N; i++) {
        double S = drand48() * 10; // Generate a random number between 0 and 10
        double snow = 0;

        if (S >= 0 && S <= 10) {
            snow = 1 / (sqrt(2 * M_PI)) * exp(-pow(S - 2, 2) / 2);
        }

        Total_snowfall += S * snow;
    }

    average_snowfall = Total_snowfall / N;
    printf("Estimated Average snowfall: %f meters\n", average_snowfall);
    return 0;
}


