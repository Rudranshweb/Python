def reverse_num(x):
    return int(str(x)[::-1])

n = int(input())

for _ in range(n):
    a, b = map(int, input().split())
    ra = reverse_num(a)
    rb = reverse_num(b)
    s = ra + rb
    print(reverse_num(s))
