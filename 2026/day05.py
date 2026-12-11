import itertools
from collections import defaultdict
from curses.ascii import isdigit

d = open(0).read().strip().split(" ")  # noqa
print(d)

ans = 0

m = defaultdict(str)


def eval_perm(perm):
    res = "0"
    for b in perm:
        b = b[1:-1]

        # [A]
        if len(b) == 1 and isdigit(b):
            if res == "0":
                res = b
            else:
                res = res + b
        # [*A]
        elif "*" in b:
            res = str(int(res) * int(b[1:]))
        # [/A]
        elif "/" in b:
            res = str(int(res) // int(b[1:]))
        # [A->B]
        elif "->" in b:
            res = res.replace(b[0], b[-1])
        # [oct]
        elif "oct" in b:
            res = oct(int(res))[2:]
        # [bksp]
        elif "bksp" in b:
            if len(res) == 1:
                res = "0"
            else:
                res = res[:-1]

        # print(b)

    return int(res)


max_length = 3
all_combinations = list(
    itertools.chain.from_iterable(
        itertools.product(d, repeat=r) for r in range(max_length + 1)
    )
)

for perm in all_combinations:
    # print(perm)
    x = eval_perm(perm)
    if not x in m:
        m[x] = "".join(perm)

for k in m:
    ans += k

for k, v in sorted(m.items()):
    print(f"{k:3d}", v)

# print(eval_perm(("[9]", "[oct]", "[/2]")))
print(ans)
