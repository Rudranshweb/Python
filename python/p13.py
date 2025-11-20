n = int(input())

i = 1
turn = ""

while n > 0:
    if n - i >= 0:
        n -= i
        last = "Ramesh"
    else:
        break

    if n - (2 * i) >= 0:
        n -= 2 * i
        last = "Suresh"
    else:
        break

    i += 1

print(last)
