g={'A':['B','C'],'B':['D','E'],'C':['F'],'D':[],'E':[],'F':[]}
visited=set()
def dfs(n):
    if n not in visited:
        print(n,end=" ")
        visited.add(n)
        for i in g[n]: dfs(i)
dfs('A')
