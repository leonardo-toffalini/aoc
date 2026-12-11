from math import ceil

d = list(map(lambda x: x.strip(), open(0).readlines()))  # noqa
d = "".join(d)
# print(d)

ans = 0


def instr_from_gen(gen, line):
    return (gen * ceil(len(line) / len(gen)))[: len(line)]


def solve(line):
    print(line)
    for i in range(1, len(line)):
        gen = line[:i]
        instr = instr_from_gen(gen, line)
        print(instr + "    " + line[:i])
        for j in range(len(instr)):
            c1, c2 = instr[j], line[j]
            if c1 == "?" and c2 != "?":
                gen = list(gen)
                gen[j % len(gen)] = c2
                gen = "".join(gen)
                instr = instr_from_gen(gen, line)
                continue
            if c2 == "?":
                continue
            if c1 != c2:
                break
        else:
            return i

    return len(line)


res = solve(d)
ans += res

print(d)
print(ans)
