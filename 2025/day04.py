rows = list(map(lambda x: list(x.strip()), open(0).readlines()))

res = 0
n, m = len(rows), len(rows[0])

changed = True
while changed:
    changed = False
    for i, row in enumerate(rows):
        for j, roll in enumerate(row):
            if roll != "@":
                continue

            cnt = 0
            for di in [-1, 0, 1]:
                for dj in [-1, 0, 1]:
                    if 0 <= i + di < n and 0 <= j + dj < m:
                        if rows[i + di][j + dj] == "@":
                            cnt += 1

            if cnt < 4 + 1:
                changed = True
                rows[i][j] = "."
                res += 1

print(res)
