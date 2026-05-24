#include <stdio.h>
#include <math.h>

int main()
{
    double x;
    double result;

    printf("Enter number: ");
    scanf("%lf", &x);

    if (x < 0 || x > 10000)
    {
        printf("Number is out of range.\n");
        return 1;
    }

    result = pow(x, 8);

    printf("%20.4lf\n", result);

    return 0;
}