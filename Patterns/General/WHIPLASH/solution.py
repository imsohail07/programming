# cook your dish here

t=int(input())
for _ in range(t):
    n,s=map(int,input().split())
    d=list(map(int,input().split()))
    a=list(map(int,input().split()))
    fast=0
    ans=s
    ok=True
    for i in range(n):
        need=max(0,(a[i]-d[i]+1)//2)
        if need>d[i]:
            ok=False
            break
        fast=max(fast,need)
    if ok:
        print(ans+4*fast)
    else:
        print(-1)
