# cook your dish here

t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    freq={}
    for x in a:
        freq[x]=freq.get(x,0)+1
    singles=sum(1 for v in freq.values() if v==1)
    if singles==0:
        print(n)
    elif singles==1:
        print(n)
    else:
        print(n-singles+2)
