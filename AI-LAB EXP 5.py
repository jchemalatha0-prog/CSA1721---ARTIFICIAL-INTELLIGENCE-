from collections import deque

def solve():
    q = deque([((3,3,1), [])])
    seen = set()
    moves = [(1,0),(2,0),(0,1),(0,2),(1,1)]

    while q:
        (m,c,b), path = q.popleft()

        if (m,c,b) == (0,0,0):
            print(path + [(m,c,b)])
            return

        if (m,c,b) in seen:
            continue
        seen.add((m,c,b))

        for x,y in moves:
            a, d = (m-x,c-y) if b else (m+x,c+y)
            if 0 <= a <= 3 and 0 <= d <= 3:
                if (a == 0 or a >= d) and (a == 3 or 3-a >= 3-d):
                    q.append(((a,d,1-b), path+[(m,c,b)]))

solve()
