#include <stdio.h>

int is_prime(int n)
{
    int i;

    if (n < 2)
    {
        return 0;
    }

    for (i = 2; i * i <= n; i++)
    {
        if (n % i == 0)
        {
            return 0;
        }
    }

    return 1;
}

int main()
{
    int N;
    int arr[100];
    int i;
    int count = 0;

    printf("Enter array size: ");
    scanf("%d", &N);

    printf("Enter elements:\n");

    for (i = 0; i < N; i++)
    {
        scanf("%d", &arr[i]);

        if (is_prime(arr[i]))
        {
            count++;
        }
    }

    printf("Number of prime numbers = %d\n", count);

    return 0;
}