#include <stdio.h>
#include <string.h>
int main(){
	char name[100];
	scanf("%s",&name);
	// printf("%s",name);
	int namelen = 0;
	namelen = strlen(name);
	// printf("%d",namelen);/
	if (name[namelen - 3] == 's' && name[namelen - 2] == 'a' && name[namelen - 1] == 'n'){
		printf("Yes");
	}
	else{
		printf("No");
	}
		return 0;
}


