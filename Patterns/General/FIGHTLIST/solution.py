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
