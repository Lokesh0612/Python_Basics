x=int(input())
if x%2==1:
    for i in range(1,x):
        if i==x-1:
            print(i,end=",")
        elif i%2==0:
            print(i,end=".")

else:
    for i in range(1,x):
        if i==x-1:
            print(i,end="")
        elif i%2==1:
            print(i,end=",")
