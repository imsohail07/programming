# cook your dish here

t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    ans=0
    mn=float('inf')
    for i in range(n):
        mn=min(mn,a[i])
        ans+=mn
    print(ans)
