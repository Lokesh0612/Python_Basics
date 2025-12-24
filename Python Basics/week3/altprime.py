a = int(input())
b = int(input())
c=0
for i in range(a,b+1):
    if i < 2:         #option edhi endhuku ante, 0&1 print avvadhu ani
        continue

    for j in range(2,i):
        if i % j == 0:
            break
    else:
        c += 1
        if c%2==1:
            print(i,end=" ")
 