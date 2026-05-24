#include <stdio.h>
#include <stdlib.h>

int has_zero(double *row, int m)
{
    int j;

    for (j = 0; j < m; j++)
    {
        if (row[j] == 0)
        {
            return 1;
        }
    }

    return 0;
}

int main()
{
    int n, m;
    int i, j;
    int new_n = 0;

    double **a;
    double **b;

    printf("Enter n and m4: ");
    scanf("%d %d", &n, &m);

    a = (double **)malloc(n * sizeof(double *));

    for (i = 0; i < n; i++)
    {
        a[i] = (double *)malloc(m * sizeof(double));
    }

    printf("Enter matrix:\n");

    for (i = 0; i < n; i++)
    {
        for (j = 0; j < m; j++)
        {
            scanf("%lf", &a[i][j]);
        }
    }

    printf("Original matrix:\n");

    for (i = 0; i < n; i++)
    {
        for (j = 0; j < m; j++)
        {
            printf("%.2lf ", a[i][j]);
        }
        printf("\n");
    }

    for (i = 0; i < n; i++)
    {
        if (!has_zero(a[i], m))
        {
            new_n++;
        }
    }

    b = (double **)malloc(new_n * sizeof(double *));

    new_n = 0;

    for (i = 0; i < n; i++)
    {
        if (!has_zero(a[i], m))
        {
            b[new_n] = a[i];
            new_n++;
        }
        else
        {
            free(a[i]);
        }
    }

    free(a);

    printf("Result matrix:\n");

    if (new_n == 0)
    {
        printf("All rows were deleted.\n");
    }
    else
    {
        for (i = 0; i < new_n; i++)
        {
            for (j = 0; j < m; j++)
            {
                printf("%.2lf ", b[i][j]);
            }
            printf("\n");
        }
    }

    for (i = 0; i < new_n; i++)
    {
        free(b[i]);
    }

    free(b);

    return 0;
}