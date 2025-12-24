def isPrime(x):
    for i in range(2,x):
        if x%i==0:
            return False
    else :
        return True
a = int(input())
b = int(input())
c=0
for i in range(a,b+1):
    if isPrime(i)==True:
        c+=1
        if(c%2==1):
            print(i,end=" ")