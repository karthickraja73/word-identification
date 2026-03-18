n=list(map(str,input().split()))
d={}
for i in n:
    value=n.count(i)
    d[i]=value
print(d)
