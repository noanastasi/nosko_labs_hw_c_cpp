#include <stdio.h>

int main()
{
    int n;
    int a[100];
    int i;

    long long product;
    long long max;

    printf("Enter n: ");
    scanf("%d", &n);

    printf("Enter elements:\n");

    for (i = 0; i < n; i++)
    {
        scanf("%d", &a[i]);
    }

    product = 1;
    max = a[0];

    for (i = 0; i < n; i++)
    {
        product = product * a[i];

        if (product > max)
        {
            max = product;
        }
    }

    printf("Max = %lld\n", max);

    return 0;
}