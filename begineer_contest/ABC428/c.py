from collections import deque

N = int(input())
leftkakko = 0
rightkakko = 0
inputhistory = []
ruiseki = []  # (balance, min_prefix) を保存

for i in range(N):
    S = input()
    if S[0] == "1":
        string = S[2]
        inputhistory.append(string)
        if string == "(":
            leftkakko += 1
        elif string == ")":
            rightkakko += 1

        balance = leftkakko - rightkakko
        # 現在までの最小値を計算（O(1)）
        prev_min = ruiseki[-1][1] if ruiseki else 0
        new_min = min(prev_min, balance)
        ruiseki.append((balance, new_min))

    elif S[0] == "2":
        string = inputhistory.pop()
        if string == "(":
            leftkakko -= 1
        elif string == ")":
            rightkakko -= 1

        if ruiseki:
            ruiseki.pop()

    else:
        pass

    # 毎回判定して出力（O(1)）
    balance = leftkakko - rightkakko
    min_ruiseki = ruiseki[-1][1] if ruiseki else 0
    if balance == 0 and min_ruiseki >= 0:
        print("Yes")
    else:
        print("No")
