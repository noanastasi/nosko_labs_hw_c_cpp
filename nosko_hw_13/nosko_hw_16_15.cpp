#include <iostream>
#include <fstream>
#include <cstring>

using namespace std;

class Address
{
protected:
    char city[30];
    char street[30];
    int house;
    int flat;

public:
    void inputAddress()
    {
        cout << "City: ";
        cin >> city;

        cout << "Street: ";
        cin >> street;

        cout << "House: ";
        cin >> house;

        cout << "Flat: ";
        cin >> flat;
    }

    void printAddress()
    {
        cout << city << ", " << street << ", "
             << house << ", flat " << flat << endl;
    }

    char* getCity()
    {
        return city;
    }
};

class EAddress
{
protected:
    char email[50];
    char page[50];
    char phone[20];

public:
    void inputEAddress()
    {
        cout << "Email: ";
        cin >> email;

        cout << "Page (- if empty): ";
        cin >> page;

        cout << "Phone: ";
        cin >> phone;
    }

    void printEAddress()
    {
        cout << "Email: " << email << endl;
        cout << "Page: " << page << endl;
        cout << "Phone: " << phone << endl;
    }

    char* getEmail()
    {
        return email;
    }
};

class Person : public Address, public EAddress
{
private:
    char name[30];
    char surname[30];

public:
    void input()
    {
        cout << "Name: ";
        cin >> name;

        cout << "Surname: ";
        cin >> surname;

        inputAddress();
        inputEAddress();
    }

    void print()
    {
        cout << surname << " " << name << endl;
        printAddress();
        printEAddress();
        cout << endl;
    }

    char* getDomain()
    {
        return strchr(email, '@') + 1;
    }
};

int main()
{
    int n, i, j;
    Person p[100];

    cout << "Enter number of people: ";
    cin >> n;

    for (i = 0; i < n; i++)
    {
        cout << "\nPerson " << i + 1 << endl;
        p[i].input();
    }

    ofstream fout("people.dat", ios::binary);

    for (i = 0; i < n; i++)
    {
        fout.write((char*)&p[i], sizeof(Person));
    }

    fout.close();

    ifstream fin("people.dat", ios::binary);

    Person q[100];

    for (i = 0; i < n; i++)
    {
        fin.read((char*)&q[i], sizeof(Person));
    }

    fin.close();

    cout << "\nPeople from same city and same email domain:\n";

    for (i = 0; i < n; i++)
    {
        for (j = i + 1; j < n; j++)
        {
            if (strcmp(q[i].getCity(), q[j].getCity()) == 0 &&
                strcmp(q[i].getDomain(), q[j].getDomain()) == 0)
            {
                q[i].print();
                q[j].print();
            }
        }
    }

    return 0;
}