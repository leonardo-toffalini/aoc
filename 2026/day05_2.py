from collections import deque
from curses.ascii import isdigit

d = open(0).read().strip().split(" ")  # noqa
print(d)


def step(res, b):
    b = b[1:-1]
    prev_res = res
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

    if len(res) > 4:
        res = prev_res
    return prev_res if len(res) > 4 else res


seen = {"0"}
q = deque(["0"])
while q:
    cur = q.popleft()
    for b in d:
        nxt = step(cur, b)
        if nxt not in seen:
            q.append(nxt)
            seen.add(nxt)

print(sum(int(s) for s in seen))
