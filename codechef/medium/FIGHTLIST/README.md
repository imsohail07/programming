# FIGHTLIST

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Final Wishlist

There are $N$ fighters standing in a row. The fighter at position $i$ has strength $P_i$. No two fighters have the same strength.

In each round, you must choose two adjacent fighters to fight. The weaker fighter is eliminated, and the stronger one stays in the row with unchanged strength; the remaining fighters close the gap, keeping their relative order. The tournament ends when only one fighter remains, so the fighter with strength $N$ is always the champion.

The champion has a wishlist of fighters they want to defeat personally, given as a binary array $B$ of length $N$: the fighter initially at position $i$ is on the wishlist if and only if $B_i = 1$.

Find the minimum number of fights the champion must take part in to personally defeat every fighter on the wishlist.

### Input Format
- The first line of input will contain a single integer $T$, denoting the number of test cases.
- Each test case consists of three lines of input.
- The first line of each test case contains a single integer $N$ — the number of fighters.
- The second line contains $N$ space-separated integers $P_1, P_2, \ldots, P_N$ — the strengths of the fighters.
- The third line contains $N$ space-separated integers $B_1, B_2, \ldots, B_N$ — the champion's wishlist.
### Output Format

For each test case, output on a new line the minimum number of fights the champion must take part in.

### Constraints
- $1 \leq T \leq 10^5$
- $1 \leq N \leq 2 \cdot 10^5$
- $P$ is a permutation of the integers from $1$ to $N$.
- $B_i \in \{0,1\}$
- If $P_i=N$, then $B_i=0$.
- The sum of $N$ over all test cases does not exceed $2 \cdot 10^5$.
### Sample 1:
Input
Output
```
3
5
2 1 5 3 4
1 1 0 1 0
5
1 4 2 5 3
0 1 0 0 1
6
6 1 4 2 5 3
0 0 0 1 0 1

```
```
4
2
4

```
### Explanation:

 **Test case 1:** The champion must defeat the fighters with strengths $1$, $2$ and $3$, and it can be shown that the champion takes part in all four fights.

 **Test case 2:** The fighter with strength $4$ defeats the fighters with strengths $1$ and $2$. The champion then defeats the fighters with strengths $4$ and $3$, fulfilling the wishlist in two fights.

## Solution

**Language:** Python  
**Runtime:** 0.26 s  
**Memory:** N/A  
**Submitted:** 2026-12-16T16:02:50.548Z  

```py
# cook your dish here


def solve_side(p,b):
    m=len(p)
    if m==0:
        return 0

    pg=[-1]*m
    ng=[m]*m
    st=[]

    for i in range(m):
        while st and p[st[-1]]<p[i]:
            st.pop()
        if st:
            pg[i]=st[-1]
        st.append(i)

    st=[]
    for i in range(m-1,-1,-1):
        while st and p[st[-1]]<p[i]:
            st.pop()
        if st:
            ng[i]=st[-1]
        st.append(i)

    dp=[0]*(m+1)
    start=[0]*m
    last=-1

    for i in range(m):
        if b[i]:
            l=max(pg[i],last)+1
            start[i]=l
            dp[i+1]=dp[l]+1
            last=i
        else:
            if last==-1:
                dp[i+1]=1
            else:
                ans=dp[last+1]+1
                if i<ng[last]:
                    ans=min(ans,dp[start[last]]+1)
                dp[i+1]=ans

    return dp[m]


t=int(input())
for _ in range(t):
    n=int(input())
    p=list(map(int,input().split()))
    b=list(map(int,input().split()))

    pos=p.index(n)

    left=solve_side(p[:pos],b[:pos])
    right=solve_side(p[pos+1:],b[pos+1:])

    print(left+right)

```

---

[View on CodeChef](https://www.codechef.com/problems/FIGHTLIST)