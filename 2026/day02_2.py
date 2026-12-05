from functools import cmp_to_key

d = list(str(open(0).read().strip()))  # noqa
c = "roygbv" * len(d)


order = "rvbgyo"


def compare(x, y):
    return order.index(x) - order.index(y)


d = sorted(d, key=cmp_to_key(compare))

i = 0

for dir in d:
    i += c[i + 1 :].index(dir) + 1

print(i)
