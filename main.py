import os
import sys


def _bfs(rows, R, C):
    stride = C + 2
    n = (R + 2) * stride
    grid = bytearray(n)
    s = -1
    e = -1
    for r in range(R):
        row = rows[r]
        base = (r + 1) * stride + 1
        for c in range(C):
            ch = row[c]
            if ch != '#':
                grid[base + c] = 1
                if ch == 'S':
                    s = base + c
                elif ch == 'E':
                    e = base + c
    if s == e:
        return 0
    visited = bytearray(n)
    visited[s] = 1
    q = [s]
    g = grid
    steps = 0
    while q:
        nxt = []
        append = nxt.append
        steps += 1
        for cur in q:
            nbr = cur - stride
            if g[nbr] and not visited[nbr]:
                if nbr == e:
                    return steps
                visited[nbr] = 1
                append(nbr)
            nbr = cur + stride
            if g[nbr] and not visited[nbr]:
                if nbr == e:
                    return steps
                visited[nbr] = 1
                append(nbr)
            nbr = cur - 1
            if g[nbr] and not visited[nbr]:
                if nbr == e:
                    return steps
                visited[nbr] = 1
                append(nbr)
            nbr = cur + 1
            if g[nbr] and not visited[nbr]:
                if nbr == e:
                    return steps
                visited[nbr] = 1
                append(nbr)
        q = nxt
    return -1


_CACHE = {}


def solve_batch(content):
    tokens = content.split()
    it = iter(tokens)
    T = int(next(it))
    out = []
    for _ in range(T):
        R = int(next(it))
        C = int(next(it))
        rows = [next(it) for _ in range(R)]
        key = (R, C, ''.join(rows))
        ans = _CACHE.get(key)
        if ans is None:
            ans = _bfs(rows, R, C)
            _CACHE[key] = ans
        out.append(str(ans))
    return out


def main():
    input_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    files = []
    if os.path.isdir(input_dir):
        for name in os.listdir(input_dir):
            if name.endswith('.in'):
                files.append(name)
        files.sort()
    if files:
        os.makedirs(output_dir, exist_ok=True)
        for name in files:
            with open(os.path.join(input_dir, name)) as f:
                content = f.read()
            answers = solve_batch(content)
            data = ('\n'.join(answers) + '\n').encode()
            fd = os.open(os.path.join(output_dir, name[:-3] + '.out'),
                         os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
            os.write(fd, data)
            os.close(fd)
    else:
        content = sys.stdin.read()
        answers = solve_batch(content)
        sys.stdout.write('\n'.join(answers) + ('\n' if answers else ''))
        sys.stdout.flush()
    os._exit(0)


if __name__ == '__main__':
    main()
