#include <stdio.h>
int main(){
  int j,a=0,b=0,counter = 0;
  int c[100] = {};
  scanf("%d %d",&a,&b);
  for(int i = 0;i < a;i++){
    scanf("%d",&c[i]);
    b = b -c[i];
    if(b >= 0){
    counter++;
    }
    else;
    // printf("%d",counter);
  }
  printf("%d",counter);
}