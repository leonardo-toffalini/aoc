d = list(map(lambda x: x.strip(), open(0).readlines()))  # noqa
print(d)

rows, cols = len(d), len(d[0])

ans = 0

for i in range(rows):
    for j in range(cols):
        if d[i][j] == "#":
            for k in range(1, min(rows - i, cols - j)):
                if d[i + k][j] + d[i][j + k] + d[i + k][j + k] == "###":
                    ans += 1

print(ans)
