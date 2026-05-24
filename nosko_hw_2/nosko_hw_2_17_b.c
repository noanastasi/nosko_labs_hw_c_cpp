#include <stdio.h>
#include <math.h>

double f(double x)
{
    return (sqrt(x * x + 1) - 1) / 2 + x;
}

double df(double x)
{
    return x / (2 * sqrt(x * x + 1)) + 1;
}

int main()
{
    double x;

    printf("Enter x: ");
    scanf("%lf", &x);

    printf("f(x) = %.6lf\n", f(x));
    printf("f'(x) = %.6lf\n", df(x));

    return 0;
}