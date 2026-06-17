#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <time.h>

double f(double x) {
    return 1 / (1 + x*x); // Function to be integrated
}

double monte_carlo_integration(int N) {
    int i;
    double sum = 0.0;
    double V = 2.0; // Volume of the region
    srand(time(NULL)); // Seed the random number generator

    for (i = 0; i < N; i++) {
        double x = -1.0 + 2.0 * ((double) rand() / RAND_MAX); // Generate random number in [-1, 1]
        sum += f(x); // Calculate f(x)
    }

    return V * (sum / N); // Return the integral estimate
}

int main(int argc, char *argv[]) {
    if (argc != 2) {
        printf("Usage: %s <N>\n", argv[0]);
        return 1;
    }

    int N = atoi(argv[1]);
    double I = M_PI / 2.0; // Analytical value of the integral
    double I_hat = monte_carlo_integration(N);
    double error = fabs(I - I_hat);

    printf("%d %e\n", N, error); // Print N and E(N)

    return 0;
}
