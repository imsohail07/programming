# cook your dish here

from bisect import bisect_left,bisect_right

t=int(input())
for _ in range(t):
    n,m=map(int,input().split())
    a=sorted(map(int,input().split()))
    b=sorted(map(int,input().split()),reverse=True)

    pref=[0]
    for x in b:
        pref.append(pref[-1]+x)

    ans=bisect_left(pref,n)

    for i in range(m):
        rem=n-bisect_right(a,b[i])

        if i==0:
            total=pref[m]-b[i]
        else:
            total=pref[m]-b[i]

        if total<rem:
            continue

        lo=0
        hi=m-1

        while lo<hi:
            mid=(lo+hi)//2

            if i>=mid:
                capacity=pref[mid]
            else:
                capacity=pref[mid+1]-b[i]

            if capacity>=rem:
                hi=mid
            else:
                lo=mid+1

        ans=min(ans,lo+1)

    if ans>m:
        print(-1)
    else:
        print(ans)
