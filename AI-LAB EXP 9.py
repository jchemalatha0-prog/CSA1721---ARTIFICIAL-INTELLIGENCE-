from itertools import permutations
g=[[0,10,15],[10,0,20],[15,20,0]]
p=list(permutations([1,2]))
best=min(p,key=lambda x: sum(g[a][b] for a,b in zip((0,)+x,x+(0,))))
print("Minimum cost:",sum(g[a][b] for a,b in zip((0,)+best,best+(0,))))
