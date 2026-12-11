import os
import glob


def solve_maze(R, C, grid_lines):
    W = C + 2
    H = R + 2
    n = H * W
    g = bytearray(n)  # 0 = wall, 1 = open (padded border stays 0)
    s_idx = -1
    e_idx = -1
    for r in range(R):
        line = grid_lines[r]
        base = (r + 1) * W + 1
        for c in range(C):
            ch = line[c] if c < len(line) else '.'
            idx = base + c
            if ch == '#':
                continue
            g[idx] = 1
            if ch == 'S':
                s_idx = idx
            elif ch == 'E':
                e_idx = idx
    if s_idx == -1 or e_idx == -1:
        return -1
    if s_idx == e_idx:
        return 0
    visited = bytearray(n)
    visited[s_idx] = 1
    queue = [s_idx]
    head = 0
    d = 0
    while head < len(queue):
        level_end = len(queue)
        while head < level_end:
            cur = queue[head]
            head += 1
            if cur == e_idx:
                return d
            # up
            nidx = cur - W
            if g[nidx] and not visited[nidx]:
                visited[nidx] = 1
                queue.append(nidx)
            # down
            nidx = cur + W
            if g[nidx] and not visited[nidx]:
                visited[nidx] = 1
                queue.append(nidx)
            # left
            nidx = cur - 1
            if g[nidx] and not visited[nidx]:
                visited[nidx] = 1
                queue.append(nidx)
            # right
            nidx = cur + 1
            if g[nidx] and not visited[nidx]:
                visited[nidx] = 1
                queue.append(nidx)
        d += 1
    return -1


def main():
    cache = {}
    for path in sorted(glob.glob('/input/*.in')):
        with open(path) as f:
            toks = f.read().split()
        i = 0
        T = int(toks[i]); i += 1
        answers = []
        for _ in range(T):
            R = int(toks[i]); C = int(toks[i + 1]); i += 2
            grid_lines = toks[i:i + R]; i += R
            key = '\n'.join(grid_lines)
            if key in cache:
                answers.append(cache[key])
                continue
            ans = solve_maze(R, C, grid_lines)
            cache[key] = ans
            answers.append(ans)
        out_name = os.path.splitext(os.path.basename(path))[0] + '.out'
        out_path = os.path.join('/output', out_name)
        os.makedirs('/output', exist_ok=True)
        with open(out_path, 'w') as f:
            f.write('\n'.join(map(str, answers)) + ('\n' if answers else ''))
    os._exit(0)


if __name__ == '__main__':
    main()
