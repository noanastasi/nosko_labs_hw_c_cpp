#include <iostream>
#include <cmath>

using namespace std;

class Time
{
private:
    int hours;
    int minutes;
    int seconds;

public:
    Time(int h, int m, int s)
    {
        hours = h;
        minutes = m;
        seconds = s;
    }

    int toSeconds()
    {
        return hours * 3600 + minutes * 60 + seconds;
    }

    int difference(Time other)
    {
        return abs(toSeconds() - other.toSeconds());
    }
};

class Date
{
private:
    int year;
    int month;
    int day;

    Date(int y, int m, int d)
    {
        year = y;
        month = m;
        day = d;
    }

public:
    static Date* createDate(int y, int m, int d)
    {
        static Date date(y, m, d);
        return &date;
    }

    void print()
    {
        cout << day << "." << month << "." << year << endl;
    }
};

int main()
{
    int h1, m1, s1;
    int h2, m2, s2;

    cout << "Enter first time:\n";
    cin >> h1 >> m1 >> s1;

    cout << "Enter second time:\n";
    cin >> h2 >> m2 >> s2;

    Time t1(h1, m1, s1);
    Time t2(h2, m2, s2);

    cout << "Difference in seconds: "
         << t1.difference(t2) << endl;

    int y, m, d;

    cout << "Enter date:\n";
    cin >> y >> m >> d;

    Date* date = Date::createDate(y, m, d);

    cout << "Date: ";
    date->print();

    return 0;
}