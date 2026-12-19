# a=3
# b=3
# x=a+b
# print(x)
# print(a+b)

# class solution:
#     def bfs(graph,source,dist):
#         queue=deque([(source,0)])
#         visited={source}



from functools import cache
class Solution:
    def minimumChanges(self, s: str, k: int) -> int:
        n=len(s)
        @cache
        def getcost(a,b):
            ln=b-a+1
            mincost=float("inf")
            for i in range(1,ln):
                if ln%i!=0:
                    continue
                coat=0
                for j in range(i):
                    l=j+a
                    r=l+((ln//i)-1)*i
                    while l<r:
                        if s[l]!=s[r]:
                            coat+=1
                        l+=i
                        r-=i
                mincost=min(coat,mincost)
            return mincost
        @cache
        def solve(s,q,k):
            if k==0:
                if q==len(s):
                    return 0
                return float("inf")
            if k>n//2:
                return float("inf")
            mincost=float("inf")
            for i in range(q+1,len(s)):
                rem=solve(s,i+1,k-1)
                if rem==float("inf"):
                    continue
                mincost=min(mincost,getcost(q,i)+rem)
            return mincost
        return solve(s,0,k)   

def solve(a):
    if a<4:
        return False
    for i in range(2,a):
        if a%i==0:
            return True
    return False
t=int(input())
for _ in range(t):
    n=int(input())
    user=set()
    arr=[]
    for i in range(1,n+1):
        for j in range(1,n+1):
            if solve(i*j) and j not in user:
                arr.append((j,i))
                user.add(j)
                break
        else:
            break
    if len(arr)!=n:
        print(-1) 
    else:
        print(*(j for j,i in arr))

t=int(input())
for _ in range(t):
    n=int(input())
    height=list(map(int,input().split()))
    left=[]
    right=[]
    m=max(height) 
    f=Counter(height)
    for i in range(len(sorted(f))):
        if height[i]==m:
            left.append(height[i])
            f[height[i]]-=1
        else:
            left.append(height[i])
            f[height[i]]-=1
            if f[height[i]] >0:
                
                right.append(height[i])
                f[height[i]]-=1
    left.sort()
    right.sort(reverse=True)
    res=left+right
    print(len(res))
    print(*res)


from collections import Counter
t=int(input())
for i in range(t):
    n=int(input())
    arr=list(map(int,input().split()))
    l,r=[],[]
    f=Counter(arr)
    m=max(arr)
    for i in sorted(f):
        l.append(i)
        f[i]-=1
        if i!=m and f[i]>0:
            r.append(i)
            f[i]-=1
    res=len(l)+len(r)
    for x in f:
        while f[x]>0:
            l.append(x)
            f[x]-=1
    l.sort()
    r.sort(reverse=True)
    print(res)
    print(*(l+r))

class solution:
    def __init__(self,n):
        self.p=[i for i in range(0,n)]
        self.rank=[0]*n
    def find(self,x):
        if x==self.parent[x]:
            return x
        self.parent[x]=self.find(self.parent[x])
        return self.parent[x]
    def union(u,v):
        pu=self.find(u)
        pv=self.find(v)
        if pu==pv:
            return 
        if self.rank[pu]<self.rank[pv]:
            self.parent[pu]=pv 
        elif self.rank[pu]>self.rank[pv]:
            self.parent[pv]=pu
        else:
            self.parent[pv]=pu
            self.rank[pu]+=1


t=int(input())
for _ in range(t):
    n,x=map(int,input().split())
    arr=list(map(int,input().split()))
    arr.insert(0,x)
    res=[]
    for i in range(len(arr)):
        q=max(arr[:i+1])*i
        res.append(q)
    print(res)
    





        

        