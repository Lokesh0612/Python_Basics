def f(a):
    if a==0:
        return 0
    elif a%2==0:
        return f(a//2)+1
    else:
        return f(a-1)+1
print(f(7))
