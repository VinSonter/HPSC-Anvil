#include <stdlib.h>
#include <stdio.h>
#include <time.h>
#include <math.h>

double sample_interval(const double a, const double b) {
    double x = ((double)rand()) / ((double)RAND_MAX);
    return (b - a) * x + a;
}

double func(double *x, int dim) {
    double sum = 1.0;
    for (int i = 0; i < dim; ++i) {
        sum += x[i];
    }
    return sum;
}

int main(int argc, char **argv) {
    if (argc < 2) {
        fprintf(stderr, "Usage: %s <number_of_samples>\n", argv[0]);
        return EXIT_FAILURE;
    }

    const int dim = 10; // Dimension of the integration region R
    const double volume = pow(2.0, dim); // 2^10, the volume of R
    const double xL = -1.0; // Lower bound of integration
    const double xR = 1.0; // Upper bound of integration
    srand((unsigned int)time(NULL)); // Seed the random number generator
    long long int N = atoll(argv[1]); // Number of samples from command line

    double x[dim]; // Array to hold the random sample points
    double integral = 0.0;

    // Monte Carlo integration over N samples
    for (long long int i = 0; i < N; ++i) {
        // Generate a random point within the 10-dimensional space
        for (int j = 0; j < dim; ++j) {
            x[j] = sample_interval(xL, xR);
        }
        // Accumulate the function evaluations
        integral += func(x, dim);
    }

    // Scale the accumulated sum by the volume of the integration region and number of samples
    integral *= volume / N;

    // Calculate the relative error based on the known exact integral value
    double exact_integral = pow(2, dim);
    double relative_error = fabs(exact_integral - integral) / exact_integral;

    // Output the results
    printf("N (Number of Samples): %lld\n", N);
    printf("Integral approximation: %1.5e\n", integral);
    printf("Relative error: %1.5e\n", relative_error);

    return EXIT_SUCCESS;
}

