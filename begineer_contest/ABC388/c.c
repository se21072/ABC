#include <stdio.h>
int main(){
int mochi;
int size[500000] = {};
scanf("%d",&mochi);
// printf("%d",mochi);
int count = 0;
for(int i = 0;i < mochi;i++){
	scanf("%d",&size[i]);
	// printf("%d\n",size[i]);
}
for(int i = 0;i < mochi;i++){
	for(int j = i;j < mochi;j++){
		if(size[i] <= (size[j] / 2)){
			count ++;
		}
	}
}
printf("%d",count);
}