with open("input.txt", "r") as f:
    data = list(map(lambda x: x.strip(), f.readlines()))

n = 12
res = 0

for line in data:
    line = list(map(int, line))
    cur = 0
    stop = 0
    for i in range(n):
        m = max(line[stop : (len(line) - n + 1 + i)])
        cur += 10 ** (n - 1 - i) * m
        stop = line[stop:].index(m) + 1 + stop
    res += cur

print(res)
