from collections import deque

def solve(a, b, target):
    q = deque([(0, 0)])
    seen = set()

    while q:
        x, y = q.popleft()
        if (x, y) in seen:
            continue
        seen.add((x, y))
        print(x, y)

        if x == target or y == target:
            return

        t = min(x, b-y)
        u = min(y, a-x)

        q.extend([(a,y), (x,b), (0,y), (x,0),
                  (x-t,y+t), (x+u,y-u)])

solve(4, 3, 2)
