#include <stdio.h>
#
int main(){
//   char a,b;
//   scanf("%c %c",&a,&b);
//   int int_a,int_b;
//   int_a = (int)a;
//   int_b = (int)b;
//   printf("%d %d",int_a,int_b);
//   if(a != b){
//   printf("%d\n",6-int_a-int_b);
// }
// else
// printf("-1");
int a,b;
scanf("%d %d",&a,&b);
if(a != b)
printf("%d",6-a-b);
else
printf("-1");
}