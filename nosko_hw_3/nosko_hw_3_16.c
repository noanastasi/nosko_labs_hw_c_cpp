#include <stdio.h>
#include <math.h>
#include <stdlib.h>

int main()
{
    int x1, y1, r1;
    int x2, y2, r2;

    double d;

    printf("Enter x1 y1 r1: ");
    scanf("%d %d %d", &x1, &y1, &r1);

    printf("Enter x2 y2 r2: ");
    scanf("%d %d %d", &x2, &y2, &r2);

    d = sqrt((x2 - x1) * (x2 - x1) +
             (y2 - y1) * (y2 - y1));

    if (d <= r1 + r2 && d >= abs(r1 - r2))
    {
        printf("Circles intersect.\n");
    }
    else
    {
        printf("Circles do not intersect.\n");
    }

    return 0;
}