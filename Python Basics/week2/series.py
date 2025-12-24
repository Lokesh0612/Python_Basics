# x = int (input())
# num=1
# count=1
# for i in range(x):
#     print(num,end=" ")
#     num = num + count
#     count = count + 1
# #




# Print series: 1, 2, 4, 7, 11, 16, 22 ...

n = int(input("Enter how many terms you want: "))

num = 1   # first term
diff = 1  # difference starts with 1

for i in range(n):   # loop runs n times
    print(num, end=" ")
    num = num + diff   # add current difference
    diff = diff + 1    # increase difference by 1

a=0
b=0
c=0
for i in range(10, 100):
    if i % 6 ==0:
        a += 1
    if i % 9 == 0:
        b += 1
        if i % 6==0:
            print(i)
            c+=1
print(a,b,c)







