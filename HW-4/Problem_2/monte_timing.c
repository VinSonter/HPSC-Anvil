#include <stdlib.h>
#include <stdio.h>
#include <time.h>
#include <math.h>
#include <omp.h>

double sample_interval(const double a, const double b, unsigned int *seed) {
    double x = ((double)rand_r(seed)) / ((double)RAND_MAX);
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

    // Start the timer
    double start_time = omp_get_wtime();

    const int dim = 10; // Dimension of the integration region R
    const double volume = pow(2.0, dim); // Volume of R
    const double xL = -1.0; // Lower bound of integration
    const double xR = 1.0; // Upper bound of integration
    long long int N = atoll(argv[1]); // Number of samples from command line

    double integral = 0.0;
    double exact_integral = pow(2, dim);
    double relative_error;

    // Setting the number of threads
    omp_set_num_threads(4); // Use 2 or 4 as required

    // Parallelize the Monte Carlo integration
    #pragma omp parallel reduction(+:integral)
    {
        int i, j;
        double x[dim];
        unsigned int seed = (unsigned int)time(NULL) ^ omp_get_thread_num();

        #pragma omp for
        for (i = 0; i < N; ++i) {
            // Generate a random point within the 10-dimensional space
            for (j = 0; j < dim; ++j) {
                x[j] = sample_interval(xL, xR, &seed);
            }
            // Accumulate the function evaluations
            integral += func(x, dim);
        }
    }

    // Final calculations outside of the parallel region
    integral *= volume / N;
    relative_error = fabs(exact_integral - integral) / exact_integral;

    // Stop the timer
    double end_time = omp_get_wtime();

    // Output the results
    printf("N (Number of Samples): %lld\n", N);
    printf("Integral approximation: %1.5e\n", integral);
    printf("Relative error: %1.5e\n", relative_error);
    printf("Wall time: %f seconds\n", end_time - start_time);

    return EXIT_SUCCESS;
}

