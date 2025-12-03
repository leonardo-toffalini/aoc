with open("input.txt", "r") as f:
    data = f.read().strip()

ranges = list(map(lambda x: x.strip(), [line for line in data.split(",")]))
res = 0

for r in ranges:
    start, end = map(int, r.split("-"))
    for id in range(start, end + 1):
        s = str(id)
        for i in range(2, len(s) + 1):
            if len(s) % i == 0 and s[: len(s) // i] * i == s:
                res += int(s)
                break

print(res)

