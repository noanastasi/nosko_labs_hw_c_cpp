#include <stdio.h>

int main()
{
    int n, m;
    int a[100][100];

    int i, j;

    int first = -1;
    int last = -1;

    printf("Enter n and m: ");
    scanf("%d %d", &n, &m);

    printf("Enter matrix:\n");

    for (i = 0; i < n; i++)
    {
        for (j = 0; j < m; j++)
        {
            scanf("%d", &a[i][j]);
        }
    }

    for (i = 0; i < n; i++)
    {
        int all_negative = 1;

        for (j = 0; j < m; j++)
        {
            if (a[i][j] >= 0)
            {
                all_negative = 0;
                break;
            }
        }

        if (all_negative)
        {
            if (first == -1)
            {
                first = i;
            }

            last = i;
        }
    }

    if (first != -1 && last != -1 && first != last)
    {
        for (j = 0; j < m; j++)
        {
            int temp = a[first][j];
            a[first][j] = a[last][j];
            a[last][j] = temp;
        }
    }

    printf("Result matrix:\n");

    for (i = 0; i < n; i++)
    {
        for (j = 0; j < m; j++)
        {
            printf("%d ", a[i][j]);
        }

        printf("\n");
    }

    return 0;
}