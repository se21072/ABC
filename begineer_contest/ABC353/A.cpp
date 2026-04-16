#include <iostream>
using namespace std;
int main() {
    int a[1000],index;
    int count = 0;
    cin >> index;
    for(int i = 0;i < index;i++){
      cin >> a[i];
      if(a[0] < a[i]){
      count = i+1;
      break;
      }
      else;
    }
    if(count != 0)
    cout << count;
    else
    cout << "-1";
}
