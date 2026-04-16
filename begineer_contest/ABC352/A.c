#include <stdio.h>
int main(){
  int a,b,c,d;
  scanf("%d %d %d %d",&a,&b,&c,&d);
  if( (b >= d && c <= d) || (d >= b && d <=c))
  printf("Yes");
  else
  printf("No");
}