#include <iostream>
#include <vector>
using namespace std;

int main() {
    int loop;
    cin >> loop;

    vector<int> len;

    for (int i = 0; i < loop; ++i) {
        int sum = 0;
        int command;
        cin >> command;

        if (command == 1) {
            int value;
            cin >> value;
            len.push_back(value);
        } else if (command == 2) {
            if (!len.empty()) {
                len.erase(len.begin());
            }
        } else if (command == 3) {
            int limit;
            cin >> limit;
            for (int j = 0; j < limit - 1 && j < len.size(); ++j) {
                sum += len[j];
            }
            cout << sum << endl;
        }
    }

    return 0;
}