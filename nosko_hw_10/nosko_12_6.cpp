#include <iostream>
#include <iomanip>
#include <cmath>

using namespace std;

int main()
{
    double x;
    char comma;

    cout << "Enter numbers separated by commas:\n";

    while (cin >> x)
    {
        if (x <= 0)
        {
            cout << "None";
        }
        else
        {
            double y = log(x);

            cout << scientific << setw(12) << y << " ";
            cout << fixed << setw(12) << y;
        }

        cout << endl;

        cin >> comma;
    }

    return 0;
}