#include <iostream>
#include <string>

using namespace std;

int main()
{
    string s;
    char c;
    int i;

    cout << "Enter string:\n";
    getline(cin, s);

    cout << "Enter symbol: ";
    cin >> c;

    for (i = 0; i < s.length(); i++)
    {
        if (s[i] == c)
        {
            s.erase(i, 1);
            i--;
        }
    }

    cout << "Result:\n";
    cout << s << endl;

    return 0;
}