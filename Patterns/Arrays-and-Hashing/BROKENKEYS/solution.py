# cook your dish here
t=int(input())
for _ in range(t):
    n=int(input())
    s=input()
    bad=set()
    i=0
    while i<n:
        j=i
        while j<n and s[j]==s[i]:
            j+=1
        if (j-i)%2!=0:
            bad.add(s[i])
        i=j
    ans=""
    for c in "abcdefghijklmnopqrstuvwxyz":
        if c not in bad:
            ans+=c
    print(ans)
