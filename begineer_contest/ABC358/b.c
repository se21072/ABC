	#include <stdio.h>
	#include <string.h>
	int main(void)
	{
		int npeople, waitingtime;
		int tmp = 0;
		int timing[100];
		int result[1000];
		scanf("%d %d", &npeople, &waitingtime);
		for (int i = 0; i < npeople; i++)
		{
			scanf("%d", &timing[i]);
			// printf("%d ", timing[i]);
		}
		for (int j = 0; j < npeople; j++)
		{
			if (tmp >= timing[j])
			{
				tmp = tmp + waitingtime;
				result[j] = tmp;
			}
			else
			{
				tmp = timing[j] +waitingtime;
				result[j] = tmp;
			}
		}
		for(int m = 0;m < npeople;m++){
			printf("%d\n",result[m]);
		}
	}