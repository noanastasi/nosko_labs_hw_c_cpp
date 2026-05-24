#include <stdio.h>
#include <string.h>

struct Employee
{
    char surname[50];
    char name[50];
    char gender;
    int day;
    int month;
    int year;
    char position[50];
};

void input_employees(struct Employee p[], int n)
{
    int i;

    for (i = 0; i < n; i++)
    {
        printf("Employee %d\n", i + 1);

        printf("Surname: ");
        scanf("%s", p[i].surname);

        printf("Name: ");
        scanf("%s", p[i].name);

        printf("Gender: ");
        scanf(" %c", &p[i].gender);

        printf("Birth date day month year: ");
        scanf("%d %d %d", &p[i].day, &p[i].month, &p[i].year);

        printf("Position: ");
        scanf("%s", p[i].position);
    }
}

void most_common_position(struct Employee p[], int n)
{
    int i, j;
    int count, max_count = 0;
    char result[50];

    for (i = 0; i < n; i++)
    {
        count = 0;

        for (j = 0; j < n; j++)
        {
            if (strcmp(p[i].position, p[j].position) == 0)
            {
                count++;
            }
        }

        if (count > max_count)
        {
            max_count = count;
            strcpy(result, p[i].position);
        }
    }

    printf("Most common position: %s\n", result);
}

void same_names(struct Employee p[], int n)
{
    int i, j;
    int found = 0;

    printf("Employees with same names:\n");

    for (i = 0; i < n; i++)
    {
        for (j = i + 1; j < n; j++)
        {
            if (strcmp(p[i].name, p[j].name) == 0)
            {
                printf("%s %s and %s %s\n",
                       p[i].surname, p[i].name,
                       p[j].surname, p[j].name);
                found = 1;
            }
        }
    }

    if (!found)
    {
        printf("No employees with same names.\n");
    }
}

void surnames_by_letter(struct Employee p[], int n, char letter)
{
    int i;
    int found = 0;

    printf("Employees whose surnames start with %c:\n", letter);

    for (i = 0; i < n; i++)
    {
        if (p[i].surname[0] == letter)
        {
            printf("%s %s\n", p[i].surname, p[i].name);
            found = 1;
        }
    }

    if (!found)
    {
        printf("No such employees.\n");
    }
}

int main()
{
    struct Employee p[100];
    int n;
    char letter;

    printf("Enter number of employees: ");
    scanf("%d", &n);

    input_employees(p, n);

    most_common_position(p, n);
    same_names(p, n);

    printf("Enter letter: ");
    scanf(" %c", &letter);

    surnames_by_letter(p, n, letter);

    return 0;
}