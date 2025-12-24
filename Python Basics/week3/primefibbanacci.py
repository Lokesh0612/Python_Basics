def isPrime(x):
    for i in range(2,x):
        if x%i==0:    
            return False
    return True
g=int(input())
f=int(input())
a=0
b=1
for i in range(g,f+1):
    if isPrime(i):
        print(i)
    c=a+b
    a=b
    b=c






