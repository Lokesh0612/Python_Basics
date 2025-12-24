
a=int(input())
b=int(input())
if a<0 or b<0:
    print("Invalid input")
else:
    if a>b:
        a,b=b,a
    found = False
    for num in range(a,b+1):
        temp=num
        rev=0
        while temp>0:
            digit=temp%10
            rev=rev*10+digit
            temp//=10
        if num==rev:
            print(num)
            found=True
    if not found:
        print("No palindrome")