#include <iostream>
using namespace std;

int main(){
    string s;
    cout << "Enter a string: ";
    cin >> s;
    int n = s.length(); 
    // abcde - n = 5, n/2 = 2
    for (int i=0;i<n/2;i++){
        char c = s[i];
        s[i] = s[n-i-1];
        s[n-i-1] = c;
    }

    cout << "Reversed: " << s << endl;
    return 0;
}