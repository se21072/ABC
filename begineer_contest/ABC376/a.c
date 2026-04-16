#include <stdio.h>
int main(){
	int pushtimes,keikajikan;
	int times[100];
	scanf("%d %d",&pushtimes,&keikajikan);
	for(int i = 0;i < pushtimes;i++){
		scanf("%d",&times[i]);
	}
	int def = times[0];
	int ans = 0;
	ans ++;
	int j = 0;
	for(int i = 0;i < pushtimes;i++){
		def = times[i] - times[j];
		if(def >= keikajikan){
			// printf("%d %d",i,def);
			ans++;
			j = i;
		}
	}
	printf("%d",ans);
}