def solve(n):
    cols = []          # cols[r] = column of the queen in row r
    solutions = []

    def safe(r, c):
        for pr, pc in enumerate(cols):
            if pc == c or abs(pc - c) == r - pr:
                return False
        return True

    def place(r):
        if r == n:
            solutions.append(cols[:])
            return
        for c in range(n):
            if safe(r, c):
                cols.append(c)
                place(r + 1)
                cols.pop()          # backtrack

    place(0)
    return solutions


def show(sol):
    n = len(sol)
    for r in range(n):
        print(" ".join("Q" if sol[r] == c else "." for c in range(n)))


text = input("Enter board size N (press Enter for default 8): ").strip()
n = int(text) if text else 8

if n < 1:
    print("N must be at least 1.")
else:
    sols = solve(n)
    print(f"\nBoard size {n}x{n}: {len(sols)} solution(s) found.")
    if sols:
        print("\nFirst solution:")
        show(sols[0])
