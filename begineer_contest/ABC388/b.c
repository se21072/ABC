#include <stdio.h>
int main()
{
	int snake;
	int k;
	int num[120][120];
	scanf("%d %d", &snake, &k);
	// printf("%d %d",snake,k);
	for (int i = 0; i < snake; i++)
	{
		scanf("%d %d", &num[i][0], &num[i][1]);
		// printf("%d %d", num[i][0], num[i][1]);
	}
	int max[102] = {};
	// printf("%d\n",num[1][1]);
	for (int j = 1; j <= k; j++)
	{

		for (int i = 0; i < snake; i++)
		{
			if (max[j - 1] <= num[i][0] * (num[i][1] + j))
			{
				max[j - 1] = num[i][0] * (num[i][1] + j);
			}
			else
			{
			}
		}
	}

	for (int j = 1; j <= k; j++)
	{
		printf("%d\n", max[j - 1]);
	}
	// printf("%d",max[1]);
}