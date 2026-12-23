# cook your dish here

t=int(input())
for _ in range(t):
    n=int(input())
    s=input()
    freq=[1,0,0]
    cur=0
    lose=0
    for i in range(1,n):
        if s[i]!=s[i-1]:
            cur+=1
        lose+=freq[(cur-1)%3]
        freq[cur%3]+=1
    total=n*(n+1)//2
    print(total-lose)
