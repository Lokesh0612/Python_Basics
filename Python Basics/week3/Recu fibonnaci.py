def fib(n,a=0,b=1):
    if n==0:
        return a
    c=a+b
    return fib(n-1,b,c)
print(fib(n=5))