from collections import defaultdict

d = list(map(lambda x: int(x.strip()), open(0).readlines()))  # noqa

m = defaultdict(int)
for x in d:
    m[x] += 1

s = sorted(m.items(), key=lambda kv: kv[1], reverse=True)

ans = 1
for k, v in s[:3]:
    ans *= k

print("Part 1:")
print("    ", ans)


s = sorted(m.items(), key=lambda kv: kv[1], reverse=False)

ans = 1
for k, v in s[:3]:
    ans *= k

print("Part 2:")
print("    ", ans)
