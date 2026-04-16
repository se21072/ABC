#include <stdio.h>
#include <ctype.h>
#include <iostream>
#include <algorithm>
using namespace std;
int main(){
	string a = "Atcoder";
	string b = "Land";
	string c,d;
	cin >> c >> d;
	if(a == c && b == d)
	cout << "Yes";
	else
	cout << "No";		
}