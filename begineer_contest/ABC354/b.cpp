#include <iostream>
using namespace std;
int main()
{
	int vec_a[100] = {};
	int vec_b[100] = {};
	int vec_and[200] = {};
	int asize, bsize, i = 0;
	cin >> asize >> bsize;
	for (int i = 0; i < asize; i++)
	{
		cin >> vec_a[i];
		// cout << vec_a[i] << endl;
	}
	for (int j = 0; j < bsize; j++)
	{
		cin >> vec_and[j];
		// cout << vec_and[j] << endl;
	}
	for (int i = bsize; i < asize + bsize; i++)
	{
		int j = -1;
		j++;
		vec_and[i] = vec_a[j];
		// cout << vec_a[j] << endl;
		// cout << vec_and[i] << endl;
	}
	for (int i = 0; i < asize + bsize; i++)
	{
		cout << vec_and[i];
	}
}