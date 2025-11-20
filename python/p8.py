def last_digit(a, b):
    return pow(a, b, 10)

n = int(input())

for _ in range(n):
    a, b = map(int, input().split())
    print(last_digit(a % 10, b))
