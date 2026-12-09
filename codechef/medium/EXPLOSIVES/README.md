# EXPLOSIVES

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Explosives

There are $N$ targets on a number line. The $i$-th target is at coordinate $A_i$; several targets may share a coordinate.

You also have $M$ explosives, the $j$-th of which has power $B_j$. Each explosive can be used at most once. When you use an explosive of power $X$, you choose exactly one of the following effects:

- destroy every remaining target whose coordinate is at most $X$; or
- destroy any $X$ remaining targets of your choice (if fewer than $X$ targets remain, all of them are destroyed).

Find the minimum number of explosives you need to use to destroy all $N$ targets, or report that this is impossible even if you use all of them.

### Input Format
- The first line of input will contain a single integer $T$, denoting the number of test cases.
- Each test case consists of three lines of input. The first line of each test case contains two space-separated integers $N$ and $M$ — the number of targets and the number of explosives. The second line contains $N$ space-separated integers $A_1, A_2, \ldots, A_N$ — the coordinates of the targets. The third line contains $M$ space-separated integers $B_1, B_2, \ldots, B_M$ — the powers of the explosives.
### Output Format

For each test case, output on a new line the minimum number of explosives needed to destroy all the targets, or $-1$ if it is impossible.

### Constraints
- $1 \leq T \leq 10^4$
- $1 \leq N, M \leq 2 \cdot 10^5$
- $1 \leq A_i \leq N$
- $1 \leq B_j \leq N$
- The sum of $N$ over all test cases does not exceed $2 \cdot 10^5$.
- The sum of $M$ over all test cases does not exceed $2 \cdot 10^5$.
### Sample 1:
Input
Output

```
4
3 2
1 2 3
3 1
5 3
1 1 1 5 5
3 1 1
4 2
4 4 4 4
1 2
4 3
4 4 3 4
2 2 3
```

```
1
2
-1
2
```

### Explanation:

 **Test case $1$:**  The explosive of power $3$ destroys every target at coordinate at most $3$, which is all of them.

 **Test case $2$:**  A single explosive destroys at most $3$ targets, so one is not enough. With two: use an explosive of power $1$ to destroy every target at coordinate at most $1$ (three targets), then the explosive of power $3$ to destroy the two targets at coordinate $5$.

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-09T16:18:54.596Z  

```py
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

```

---

[View on CodeChef](https://www.codechef.com/problems/EXPLOSIVES)