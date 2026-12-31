from collections import deque

def solve(start, goal):
    q = deque([(start, [])])
    seen = set()

    while q:
        s, path = q.popleft()
        if s == goal:
            return path + [s]
        if s in seen:
            continue
        seen.add(s)
        i = s.index(0)

        for j in [i-3, i+3, i-1, i+1]:
            if 0 <= j < 9 and (i//3 == j//3 or i%3 == j%3):
                a = list(s)
                a[i], a[j] = a[j], a[i]
                q.append((tuple(a), path+[s]))

    return None

start = tuple(map(int, input("Enter 9 numbers: ").split()))
print(solve(start, (1,2,3,4,5,6,7,8,0)))
