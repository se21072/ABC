#include <stdio.h>
#include <string.h>
int main()
{
	char stringa[100], stringb[100];
	int alen, blen;
	int counter = -1;
	scanf("%s %s", &stringa, &stringb);
	// printf("%s %s",stringa,stringb);
	alen = strlen(stringa);
	blen = strlen(stringb);
	if (alen >= blen)
	{
		for (int i = 0; i <= alen; i++)
		{
			if (stringa[i] == stringb[i])
				;
			else
			{
				// printf("%d",i+1)
				if(counter == -1)
					counter = i;
			}
		}
	}
	else
	{
		for (int i = 0; i <= blen; i++)
		{
			if (stringa[i] == stringb[i])
				;
			else
			{
				// printf("%d", i + 1);
				if (counter == -1)
					counter = i;
			}
		}
	}
	if (counter == -1)
		printf("0");
	else
		printf("%d", counter + 1);
}