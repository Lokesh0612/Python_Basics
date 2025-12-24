def isPrime(n):
    for i in range(2,n):
        if n%i==0:
            return False
    return True
a = int(input())
b = int(input())
c=0
for i in range(a,b):
    if isPrime(i):
        c+=1
        if c%2==1:
            print(i)