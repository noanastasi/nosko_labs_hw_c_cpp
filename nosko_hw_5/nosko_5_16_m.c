#include <stdio.h>
#include <math.h>

int main()
{
    double x, eps;
    double sum, term;
    int n = 1;

    printf("Enter x: ");
    scanf("%lf", &x);

    printf("Enter epsilon: ");
    scanf("%lf", &eps);

    if (fabs(x) >= 1.0)
    {
        printf("Error: |x| must be less than 1.\n");
        return 1;
    }

    sum = x;  
    term = x;  

    term = term * ((2.0 * n - 1) * (2.0 * n - 1) * x * x) / ((2.0 * n) * (2.0 * n + 1));

    while (fabs(term) >= eps)
    {
        sum += term; 
        n++;

        term = term * ((2.0 * n - 1) * (2.0 * n - 1) * x * x) / ((2.0 * n) * (2.0 * n + 1));
    }

    printf("arcsin(x) = %.10lf\n", sum);
    printf("Check asin(x) = %.10lf\n", asin(x));

    return 0;
}