d = list(str(open(0).read().strip()))  # noqa
c = "roygbv" * len(d)

i = 0

for dir in d:
    # print(c)
    # print(" " * i + "^")
    i += c[i + 1 :].index(dir) + 1

print(i)
