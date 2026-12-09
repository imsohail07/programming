# INCMEX

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Increasing Max

You are given an array $A$ of $N$ integers.

For each $i = 1, 2, \ldots, N$,  **in this order**, you perform the following operation:

- Choose an integer $K$ such that $1 \leq K \leq N - i + 1$.
- Replace $A_i$ with $\max(A_i, A_{i+1}, \ldots, A_{i+K-1})$.

Find the number of different arrays $A$ that can be obtained at the end. Since the answer can be large, output it modulo $998244353$.

### Input Format
- The first line of input will contain a single integer $T$, denoting the number of test cases.
- Each test case consists of two lines of input. The first line of each test case contains a single integer $N$ — the length of the array. The second line contains $N$ space-separated integers $A_1, A_2, \ldots, A_N$.
### Output Format

For each test case, output on a new line the number of different arrays that can be obtained at the end, modulo $998244353$.

### Constraints
- $1 \leq T \leq 10^4$
- $2 \leq N \leq 2 \cdot 10^5$
- $1 \leq A_i \leq N$
- The sum of $N$ over all test cases does not exceed $2 \cdot 10^5$.
### Sample 1:
Input
Output

```
3
3
1 2 3
3
3 1 2
4
2 2 3 1

```

```
6
2
4

```

### Explanation:

 **Test case $1$:**  $A_1$ can become $1$, $2$ or $3$, $A_2$ can become $2$ or $3$, and $A_3$ stays $3$. All $6$ combinations are possible: $[1, 2, 3]$, $[1, 3, 3]$, $[2, 2, 3]$, $[2, 3, 3]$, $[3, 2, 3]$ and $[3, 3, 3]$.

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-09T16:30:29.946Z  

```py
# cook your dish here

mod=998244353

t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))

    st=[]
    dp=[0]*n
    ans=1

    for i in range(n-1,-1,-1):
        while st and a[st[-1]]<=a[i]:
            st.pop()

        if st:
            dp[i]=1+dp[st[-1]]
        else:
            dp[i]=1

        st.append(i)
        ans=ans*dp[i]%mod

    print(ans)

```

---

[View on CodeChef](https://www.codechef.com/problems/INCMEX)