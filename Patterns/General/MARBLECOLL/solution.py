# cook your dish here

t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    a.sort()
    ans=sum(a)
    for i in range(n):
        cost=a[i]+(n-1)*2*a[i]
        ans=min(ans,cost)
    print(ans)
