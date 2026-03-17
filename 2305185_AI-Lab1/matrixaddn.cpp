#include <iostream>
using namespace std;

int main(){
    int m, n;
    cout << "Enter dimensions (m and n) : ";
    cin >> m >> n;
    int arr1[m][n], arr2[m][n];
    cout << "Enter matrix 1 -- "<< endl;
    for (int i=0;i<m;i++){
        for (int j=0;j<n;j++){
            cin >> arr1[i][j];
        }
    }
    cout << "Enter matrix 2 -- "<< endl;
    for (int i=0;i<m;i++){
        for (int j=0;j<n;j++){
            cin >> arr2[i][j];
        }
    }

    for (int i=0;i<m;i++){
        for (int j=0;j<n;j++){
            arr1[i][j]+=arr2[i][j];
        }
    }

    cout << "Result --" << endl;
    for (int i=0;i<m;i++){
        for (int j=0;j<n;j++){
            cout << arr1[i][j] << " ";
        }
        cout << endl;
    }
    return 0;
}