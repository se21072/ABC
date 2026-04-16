#include <iostream>
using namespace std;
int main()
{
	int n_group, car_capa, group_people[1000] = {}, tmp, ans = 0;
	cin >> n_group >> car_capa;
	for (int i = 0; i < n_group; i++)
	{
		cin >> group_people[i];
	}
	tmp = car_capa;
	for (int j = 0; j < n_group; j++)
	{
		tmp -= group_people[j];
		if(n_group == 1)
		ans = 1;
		if(j == n_group -1 || j == n_group){
			if(tmp <= group_people[j])
			ans++;
		}
		else;

		
		if(tmp < group_people[j + 1]) //次のグループが空席よりも大きい場合
		{
			ans++;
			tmp = car_capa;
		}
		else;
	}
	cout << ans;
}
