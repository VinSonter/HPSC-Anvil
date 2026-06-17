#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <time.h>

double error(double pi_N) {
  const double pi = 3.141592653589793;
  double absolute_error = fabs( pi - pi_N);
  return absolute_error;
}

double monte_carlo_pi(int N){
    // Initialize points inside circle counter
    int points_in_circle = 0;
    double pi_N, x, y, distance_squared;
    // Seed the random number generator
    srand(time(NULL));
    
    // Generate random points and count those inside the circle
    for (int i = 0; i < N; ++i) {
        // Generate random coordinates within the square [-1, 1] x [-1, 1]
        x = (double)rand() / (RAND_MAX / 2.0) - 1.0;
        y = (double)rand() / (RAND_MAX / 2.0) - 1.0;

        // Calculate distance squared from the origin
        distance_squared = x * x + y * y;

        // Check if the point falls inside the circle (distance squared less than or equal to 1)
        if (distance_squared <= 1.0) {
          points_in_circle++;
        }
    }

    // Estimate pi using the ratio of points inside the circle to total points and multiply by 4
    pi_N = 4.0 * (double)points_in_circle / (double)N;
    return pi_N;
}

int main(int argc, char **argv) {
    // convert command-line input to k
    int k = atoi( argv[1] ); 

    // Number of points to generate
    int N = pow(10, k);  

    double pi_N = monte_carlo_pi(N);
    double err = error(pi_N);

    // Print the estimated value of pi for the current N
    printf("%d %1.2e\n",N, err);

  return 0;
}

