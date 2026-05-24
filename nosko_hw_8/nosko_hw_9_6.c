#include <stdio.h>
#include <stdlib.h>

int** input_matrix(int rows, int cols)
{
    int i, j;

    int** matrix = (int**)malloc(rows * sizeof(int*));

    for (i = 0; i < rows; i++)
    {
        matrix[i] = (int*)malloc(cols * sizeof(int));
    }

    printf("Enter matrix:\n");

    for (i = 0; i < rows; i++)
    {
        for (j = 0; j < cols; j++)
        {
            scanf("%d", &matrix[i][j]);
        }
    }

    return matrix;
}

void free_matrix(int** matrix, int rows)
{
    int i;

    for (i = 0; i < rows; i++)
    {
        free(matrix[i]);
    }

    free(matrix);
}

void print_matrix(int** matrix, int rows, int cols)
{
    int i, j;

    for (i = 0; i < rows; i++)
    {
        for (j = 0; j < cols; j++)
        {
            printf("%d ", matrix[i][j]);
        }

        printf("\n");
    }
}

int main()
{
    int k;
    int rows, cols;

    int i, r, c;

    int*** matrices;

    int** sum;

    printf("Enter number of matrices: ");
    scanf("%d", &k);

    printf("Enter rows and cols: ");
    scanf("%d %d", &rows, &cols);

    matrices = (int***)malloc(k * sizeof(int**));

    for (i = 0; i < k; i++)
    {
        printf("Matrix %d:\n", i + 1);

        matrices[i] = input_matrix(rows, cols);
    }

    sum = (int**)malloc(rows * sizeof(int*));

    for (r = 0; r < rows; r++)
    {
        sum[r] = (int*)malloc(cols * sizeof(int));

        for (c = 0; c < cols; c++)
        {
            sum[r][c] = 0;
        }
    }

    for (i = 0; i < k; i++)
    {
        for (r = 0; r < rows; r++)
        {
            for (c = 0; c < cols; c++)
            {
                sum[r][c] += matrices[i][r][c];
            }
        }
    }

    printf("Sum matrix:\n");

    print_matrix(sum, rows, cols);

    for (i = 0; i < k; i++)
    {
        free_matrix(matrices[i], rows);
    }

    free(matrices);

    free_matrix(sum, rows);

    return 0;
}