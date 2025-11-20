n = int(input())

for _ in range(n):
    SH, SM, EH, EM = map(int, input().split())

    start = SH * 60 + SM
    end = EH * 60 + EM

    diff = end - start

    h = diff // 60
    m = diff % 60

    print(h, m)
