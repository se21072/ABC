def f(x):
    res = 0
    for s in str(x):
        res += int(s)
    return res


def main():
    n = int(input())

    a = [1]
    for i in range(100):
        if i == 0:
            a.append(f(a[i]))
        else:
            a.append(a[i] + f(a[i]))
    print(a)
    print(a[n])


if __name__ == "__main__":
    main()
