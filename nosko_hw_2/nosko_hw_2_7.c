#include <stdio.h>
#include <math.h>

double ellipse_area(double a, double b)
{
    return 3.1415926535 * a * b;
}

int main()
{
    double a, b;

    printf("Enter radii: ");
    scanf("%lf %lf", &a, &b);

    printf("Area = %.3lf\n", ellipse_area(a, b));

    return 0;
}