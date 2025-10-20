k, a, s = map(int, input().split())
if k > a and k > s:
    print(k)
elif a > s and a > k:
    print(a)
else:
    print(s)

