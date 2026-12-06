d = list(map(lambda x: x.strip(), open(0).readlines()))  # noqa
# print(d)

rows, cols = len(d), len(d[0])

ans = 0

for i in range(rows):
    for j in range(cols):
        if d[i][j] == "#":
            for k in range(1, min(rows - i, cols - j)):
                if d[i + k][j] + d[i][j + k] + d[i + k][j + k] == "###":
                    # print(i, j, k)
                    ans += 1

            for x in range(1, rows - i):
                for y in range(1, cols - j):
                    if i + x + y >= rows or j - x < 0 or j + y - x < 0:  # or x == y:
                        continue
                    if (
                        d[i + x][j + y] + d[i + y][j - x] + d[i + x + y][j + y - x]
                        == "###"
                    ):
                        # print(i, j, x, y)
                        ans += 1

print(ans)
