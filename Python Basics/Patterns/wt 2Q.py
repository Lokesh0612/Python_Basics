a, b = map(int, input().split())
a = abs(a)
b = abs(b)
c = 0
if a <= 0 and b<=0:
    print("Invalid Row and Column Value")
elif a<=0:
    print("Invalid Row Value")
elif b<=0:
    print("Invalid Column Value")
else:
    for i in range(1, a + 1):
        for j in range(1, b + 1):
            c += 1
            if j==b:
                print(c,end="")
            else:

                print(c, end="*")

        print()
