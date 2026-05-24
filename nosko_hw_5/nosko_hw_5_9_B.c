#include <stdio.h>

double v_iterative(int n);
double v_recursive(int n);

int main()
{
    int n;

    printf("Enter n: ");
    if (scanf("%d", &n) != 1 || n < 0)
    {
        printf("Error: n must be a non-negative integer.\n");
        return 1;
    }

    printf("Iterative v(%d) = %.6lf\n", n, v_iterative(n));

    if (n <= 25)
        printf("Recursive v(%d) = %.6lf\n", n, v_recursive(n));
    else
        printf("Recursive skipped: n is too large.\n");

    return 0;
}

double v_iterative(int n)
{
    double vi_3 = 0.0;
    double vi_2 = 0.0;
    double vi_1 = 1.5;
    double vi = 0.0;
    int i;

    if (n == 0) return 0.0;
    if (n == 1) return 0.0;
    if (n == 2) return 1.5;

    for (i = 3; i <= n; i++)
    {
        vi = ((double)(i - 2) / ((i - 3) * (i - 3) + 1)) * vi_1
             - vi_2 * vi_3 + 1.0;

        vi_3 = vi_2;
        vi_2 = vi_1;
        vi_1 = vi;
    }

    return vi_1;
}

double v_recursive(int n)
{
    if (n == 0) return 0.0;
    if (n == 1) return 0.0;
    if (n == 2) return 1.5;

    return ((double)(n - 2) / ((n - 3) * (n - 3) + 1)) * v_recursive(n - 1)
           - v_recursive(n - 2) * v_recursive(n - 3) + 1.0;
}
