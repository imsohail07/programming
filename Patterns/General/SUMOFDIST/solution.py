# cook your dish here
t=int(input())
for _ in range(t):
    a,b,d=map(int,input().split())
    x=abs(a-b)
    if d<x or (d-x)%2!=0:
        print(0)
    elif d==x:
        print(x+1)
    else:
        print(2)