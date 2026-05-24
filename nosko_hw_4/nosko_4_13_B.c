#include <stdio.h>
#include <math.h>

int main()
{
    int n;
    double x;
    double s;
    double term;
    int i;

    printf("Enter n: ");
    scanf("%d", &n);

    printf("Enter x: ");
    scanf("%lf", &x);

    s = 1;
    term = 1;

    for (i = 1; i <= n; i++)
    {
        term = term * sin(x);
        s = s + term;
    }

    printf("Sum = %.6lf\n", s);

    return 0;
}