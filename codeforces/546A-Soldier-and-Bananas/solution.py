k,n,w=map(int,input().split())
tot=0
for i in range(1,w+1):
    tot+=i*k
if tot-n<0:
    print(0)
else:
    print(tot-n)
