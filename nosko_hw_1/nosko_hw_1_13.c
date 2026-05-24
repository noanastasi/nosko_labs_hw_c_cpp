#include <stdio.h>
#include <math.h>

int main()
{
    double x;
    double result;

    printf("Enter number: ");
    scanf("%lf", &x);

    if (x <= 0)
    {
        printf("Logarithm is undefined.\n");
        return 1;
    }

    result = log10(x);

    printf("log10(x) = %.3lf\n", result);

    return 0;
}