#include <bits/stdc++.h>
 int main(){
    int count_1 = 0, count_2 = 0;
    char a[200000], b[200000];
    // scanf("%s %s", a, b);
	std::cin >> a >> b;
    while(count_1 < 200000){
        while(count_2 < 200000){
            if(a[count_1] == b[count_2]){
                // printf("%d ", count_2 + 1);
				std::cout << count_2 + 1 <<" ";
                count_2 ++;
                break;
            }
            count_2 ++;
        }
        if(b[count_2] == 0) break;
        count_1 ++;
    }
    return 0;
 }