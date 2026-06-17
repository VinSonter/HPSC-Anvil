#include <stdio.h>
#include <stdlib.h>
#include <math.h>

double approximatePi(int N) {
    double sum = 0.0;
    for (int n = 0; n <= N; n++) {
        double term = pow(-1, n) / (2*n + 1);
        sum += term;
    }
    return 4 * sum;
}

int main(int argc, char *argv[]) {
    if (argc != 2) {
        fprintf(stderr, "Usage: %s <N>\n", argv[0]);
        return 1;
    }

    int N = atoi(argv[1]);
    double piN = approximatePi(N);
    double error = fabs(piN - M_PI);

    printf("%d %.15f %.15f\n", N, piN, error);

    return 0;
}

