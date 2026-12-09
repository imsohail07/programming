# cook your dish here

t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    ans=float('inf')
    for i in range(n):
        cost=a[i]
        for j in range(n):
            if i!=j:
                cost+=min(a[j],2*a[i])
        ans=min(ans,cost)
    print(ans)
