import os
import sys

# Minimum spanning tree weight (or -1 when disconnected) via Kruskal:
# sort edges by weight, union-find with path compression + union by size.
# Token-stream parsing for speed.


def _solve_one(tokens, i, N, M):
    if N <= 1:
        return "0", i + 3 * M
    if M < N - 1:
        return "-1", i + 3 * M
    it = map(int, tokens[i:i + 3 * M])
    edges = [(w << 24) | (u << 12) | v for u, v, w in zip(it, it, it) if u != v]
    i += 3 * M
    edges.sort()
    parent = list(range(N))
    size = [1] * N
    total = 0
    taken = 0
    need = N - 1
    for key in edges:
        w = key >> 24; u = (key >> 12) & 4095; v = key & 4095
        # Find roots with path halving.
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
    return (str(total) if taken == need else "-1"), i


def _solve_bytes(data):
    tokens = data.split()
    answers = []
    i = 0
    ntok = len(tokens)
    while i < ntok:
        t = int(tokens[i])
        i += 1
        for _ in range(t):
            if i + 1 >= ntok:
                break
            N = int(tokens[i]); M = int(tokens[i + 1])
            i += 2
            ans, i = _solve_one(tokens, i, N, M)
            answers.append(ans)
    return answers


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isdir(in_dir):
        names = sorted(x for x in os.listdir(in_dir) if x.endswith(".in"))
        if names:
            for name in names:
                with open(os.path.join(in_dir, name), "rb") as fh:
                    data = fh.read()
                answers = _solve_bytes(data)
                os.makedirs(out_dir, exist_ok=True)
                with open(os.path.join(out_dir, name[:-3] + ".out"),
                          "w", encoding="utf-8") as fh:
                    fh.write("\n".join(answers) + "\n")
            return
    data = sys.stdin.buffer.read()
    sys.stdout.write("\n".join(_solve_bytes(data)) + "\n")


if __name__ == "__main__":
    main()
