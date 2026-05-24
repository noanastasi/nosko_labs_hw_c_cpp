#include <stdio.h>
#include <math.h>

int main()
{
    double eps;
    double sum = 0;
    double term;
    double pi;

    int k = 1;

    printf("Enter epsilon: ");
    scanf("%lf", &eps);

    do
    {
        term = 1.0 / (k * k);
        sum = sum + term;
        k++;
    }
    while (term >= eps);

    pi = sqrt(6 * sum);

    printf("pi = %.10lf\n", pi);

    return 0;
}