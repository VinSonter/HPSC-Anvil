#include <stdlib.h>
#include <stdio.h>
#include <time.h>
#include <math.h>
#include <omp.h>

#define PI 3.14159265358979323846

double sample_interval(const double a, const double b, unsigned int *seed) {
    double x = ((double)rand_r(seed)) / ((double)RAND_MAX);
    return (b - a) * x + a;
}

// Rastrigin function as specified in Problem 3a
double rastrigin(double *x, int dim) {
    double A = 10.0;
    double sum = A * dim;
    for (int i = 0; i < dim; ++i) {
        sum += x[i] * x[i] - A * cos(2 * PI * x[i]);
    }
    return sum;
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "Usage: %s <number_of_samples> <number_of_threads>\n", argv[0]);
        return EXIT_FAILURE;
    }

    const int dim = 10;
    const double xL = -5.12;
    const double xR = 5.12;
    const double volume = pow(xR - xL, dim);
    long long int N = atoll(argv[1]);
    int number_of_threads = atoi(argv[2]);

    double integral = 0.0;
    omp_set_dynamic(0); 
    omp_set_num_threads(number_of_threads);
    double start_time = omp_get_wtime();

    #pragma omp parallel reduction(+:integral)
    {
        double x[dim];
        unsigned int seed = time(NULL) + omp_get_thread_num();

        #pragma omp for
        for (long long int i = 0; i < N; ++i) {
            for (int j = 0; j < dim; ++j) {
                x[j] = sample_interval(xL, xR, &seed);
            }
            integral += rastrigin(x, dim);
        }
    }

    integral *= volume / N;    
    double end_time = omp_get_wtime();

    printf("N (Number of Samples): %lld, Threads: %d, Integral: %1.5e, Time: %f s\n", N, number_of_threads, integral, end_time - start_time);

    return 0;
}

