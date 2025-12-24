
a=0
b=1
count=0
x=int(input())
y=int(input())
for i in range(x,y+1):
    if count%2==0:
        print(a)
    c=a+b
    a=b
    b=c

