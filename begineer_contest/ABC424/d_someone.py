# ABC 424-D

# 行の状態を持ったbitDP

T = int(input())
for _ in range(T):
    H, W = map(int, input().split())
    S = [input() for _ in range(H)]
    # 各行の初期状態 bitmask
    init = []
    for i in range(H):
        mask = 0
        for j in range(W):
            if S[i][j] == "#":
                mask |= 1 << j
        init.append(mask)

    # allow[j'][j]：直前の行状態j'、今の行状態jが揃って 2x2 の黒ブロックを作らないか
    allow = [[True] * (1 << W) for _ in range(1 << W)]
    for j_prev in range(1 << W):
        for j_curr in range(1 << W):
            ok = True
            for col in range(W - 1):
                # 2x2 blockがすべて１なら
                if (
                    (j_prev & (1 << col))
                    and (j_prev & (1 << (col + 1)))
                    and (j_curr & (1 << col))
                    and (j_curr & (1 << (col + 1)))
                ):
                    ok = False
                    break
            allow[j_prev][j_curr] = ok

    INF = 10**9
    # 行bitDP
    dp_prev = [INF] * (1 << W)
    # 初期行のDP
    for j in range(1 << W):
        # 白から黒は許さない(init[0]の１を０にすることのみ許す)
        if (j & init[0]) == j:
            # 黒(1)を白(0)にするビット数
            dp_prev[j] = bin(init[0] ^ j).count("1")

    # 次の行以降
    for i in range(1, H):
        dp_curr = [INF] * (1 << W)
        for j_prev in range(1 << W):
            if dp_prev[j_prev] == INF:
                continue
            for j_curr in range(1 << W):
                if not allow[j_prev][j_curr]:
                    continue
                # 白から黒は許さない
                if (j_curr & init[i]) != j_curr:
                    continue
                # 黒(1)を白(0)にするビット数
                cost = bin(init[i] ^ j_curr).count("1")
                dp_curr[j_curr] = min(dp_curr[j_curr], dp_prev[j_prev] + cost)
        dp_prev = dp_curr

    ans = min(dp_prev)
    print(ans)
