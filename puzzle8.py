import heapq
import random

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)      # 0 = blank


def h(s):                                # Manhattan distance
    d = 0
    for i, t in enumerate(s):
        if t:
            g = t - 1
            d += abs(i // 3 - g // 3) + abs(i % 3 - g % 3)
    return d


def solvable(s):
    tiles = [t for t in s if t]
    inv = sum(1 for i in range(8) for j in range(i + 1, 8) if tiles[i] > tiles[j])
    return inv % 2 == 0


def neighbors(s):
    z = s.index(0)
    r, c = divmod(z, 3)
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            n = nr * 3 + nc
            l = list(s)
            l[z], l[n] = l[n], l[z]
            yield tuple(l)


def solve(start):
    pq = [(h(start), 0, start, [start])]
    seen = set()
    while pq:
        f, g, s, path = heapq.heappop(pq)
        if s == GOAL:
            return path
        if s in seen:
            continue
        seen.add(s)
        for n in neighbors(s):
            if n not in seen:
                heapq.heappush(pq, (g + 1 + h(n), g + 1, n, path + [n]))


def show(s):
    for r in range(3):
        print(" ".join(str(t) if t else "_" for t in s[r*3:r*3+3]))
    print()


def random_start():
    while True:
        s = list(range(9))
        random.shuffle(s)
        s = tuple(s)
        if solvable(s) and s != GOAL:
            return s


def read_start():
    while True:
        text = input("Enter 9 numbers 0-8 (0 = blank), e.g. 1 2 3 4 0 6 7 5 8: ").split()
        try:
            s = tuple(int(x) for x in text)
        except ValueError:
            print("Numbers only, please.")
            continue
        if sorted(s) != list(range(9)):
            print("Use each number 0 to 8 exactly once.")
        elif not solvable(s):
            print("That arrangement cannot be solved. Try another.")
        else:
            return s


print("1) Random start (default)\n2) Enter my own start")
start = read_start() if input("Choose [1/2]: ").strip() == "2" else random_start()

print("\nStart:")
show(start)
path = solve(start)
print(f"Solved in {len(path) - 1} moves:\n")
for step in path:
    show(step)
