x=int(input())
y=int(input())
if x<=0:
    print("invalid input")
else:
    a=0
    b=1
    lis=[]
    while a<=y:
        if a>=x:
            lis.append(a)
        c=a+b
        a=b
        b=c
    print(lis)
    alt=[]
    for i in range(0,len(lis),2):
        alt.append(lis[i])
    print(alt)
    if len(alt)==0:
        print("no fibanacci number")
    else:
        avg=sum(alt)/len(alt)
        print(avg)