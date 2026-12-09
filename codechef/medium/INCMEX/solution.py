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
