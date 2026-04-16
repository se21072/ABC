def is_subsequence(s, t):
    it = iter(t)
    return all(c in it for c in s)


s = input()
c = 1
while True:
    t = "io" * c
    if is_subsequence(s, t):
        print(2 * c - len(s))
        break
    c += 1
