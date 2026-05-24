#include <stdio.h>
#include <float.h>

double onestep(double x)
{
    if (x >= 0)
        return 1;
    else
        return 0;
}

double derivative(double x)
{
    if (x == 0)
        return DBL_MAX;
    else
        return 0;
}

int main()
{
    double x;

    printf("Enter x: ");
    scanf("%lf", &x);

    printf("onestep(x) = %.1lf\n", onestep(x));
    printf("Derivative = %lf\n", derivative(x));

    return 0;
}