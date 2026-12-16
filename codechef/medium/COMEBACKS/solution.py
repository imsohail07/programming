# cook your dish here

t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    seen=set()
    count=0
    for i in range(n):
        if i>0 and a[i]!=a[i-1] and a[i] in seen:
            count+=1
        seen.add(a[i])
    print(count)
