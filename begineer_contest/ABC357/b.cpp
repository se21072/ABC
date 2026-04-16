#include <stdio.h>
#include <ctype.h>
#include <iostream>
#include <algorithm>
using namespace std;
int main(){
	string a;
	int length,bigco=0,smco=0;
	cin >> a;
	length = a.length();
	// cout << a << endl << length;
	for(int i = 0;i < length;i++){
		if(isupper(a[i]))
		bigco++;
		else if(islower(a[i]))
		smco++;
		else;
	}
	if(bigco > smco){
	transform(a.begin(), a.end(), a.begin(), ::toupper);
	cout << a << endl;
	}
	else{
	transform(a.begin(), a.end(), a.begin(), ::tolower);
	cout << a << endl;	
}
}