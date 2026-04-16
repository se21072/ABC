def factorial_recursive(num):
    if num == 0:
        return 1
    else:
        return num * factorial_recursive(num - 1)


a = factorial_recursive(20)
N = int(input())
# print(a)
ans = 0
for i in range(21):
	if(N == factorial_recursive(i)):
		# print(N)
		ans = i
	else:
		pass

print(ans)