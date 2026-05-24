#include <stdio.h>

struct Point
{
    double x;
    double y;
    double z;
};

struct Sphere
{
    struct Point center;
    double radius;
};

void input_sphere(struct Sphere *s)
{
    printf("Enter center coordinates x y z: ");
    scanf("%lf %lf %lf", &s->center.x, &s->center.y, &s->center.z);

    printf("Enter radius: ");
    scanf("%lf", &s->radius);
}

void print_sphere(struct Sphere s)
{
    printf("Sphere:\n");
    printf("Center: (%.2lf, %.2lf, %.2lf)\n",
           s.center.x, s.center.y, s.center.z);
    printf("Radius: %.2lf\n", s.radius);
}

int main()
{
    struct Sphere s;

    input_sphere(&s);
    print_sphere(s);

    return 0;
}