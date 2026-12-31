g={'A':[('B',1),('C',3)],'B':[('D',1)],'C':[('D',1)],'D':[]}
h={'A':2,'B':1,'C':1,'D':0}
q=[(h['A'],0,'A')]; v=set()
while q:
    f,c,n=__import__('heapq').heappop(q)
    if n not in v:
        print(n,end=" "); v.add(n)
        for x,w in g[n]:
            if x not in v: __import__('heapq').heappush(q,(c+w+h[x],c+w,x))
