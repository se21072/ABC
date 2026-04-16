#include <bits/stdc++.h>
#include <iostream>


int main() {
    char want[200000],onhand[200000];
    int wantstr=0,onhandstr=0,i,j;
    std::cin >> want;    //配列wantに各要素に1文字入る
    std::cin >> onhand;
    // wantstr = strlen(want);
    // onhandstr = strlen(onhand);
    while(wantstr < 200000){
        while(onhandstr < 200000){
            if(want[wantstr] == onhand[onhandstr]){
                std::cout << onhandstr + 1 << " ";
                onhandstr++;
                break;
            }
            onhandstr ++;
        }
        if(onhand[onhandstr] == 0) break;
        wantstr++;
    }












    // for(i = 0;i < wantstr;i++){
    //     for(j = 0;j <onhandstr;j++){
    //         if(j == 0)
    //         j = ans[i];
    //         if(want[i] ==  onhand[j]){
    //         ans[i+1] = j+1;
    //         if(ans[i] < ans[i+1])
    //         cout << ans[i+1] << " ";
    //         j = 10000000;
    //         }
    //     }
    // }//入力したかった各文字が実際に打った文字のどこにあるかを多重ループで判定する（場所はj)
    // cout << wantstr << " " << onhandstr;
    return 0;
}
