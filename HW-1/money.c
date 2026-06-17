#include <stdio.h>
#include <math.h>

int main() {
    double principal = 1000; // Initial investment
    double rate = 0.05;      // Interest rate
    double years;

    printf("Enter the number of years: ");
    scanf("%lf", &years);

    double amount = principal * pow(1 + rate, years);
    
    printf("Amount after %.2lf years: %.2lf\n", years, amount);

    return 0;
}


