# characters print in loop
x=int(input())
for i in range(0,x):
    if(i%3==0):
        print("1",end="")
    elif(i%3==1):
        print("a",end="")
    elif(i%3==2):
        print("@",end="")

    if i != x - 1:
        print(",",end="")


#
# for i in range(x-1):
#     if (x - 1) % 3 == 0:
#         print(1,end=".")
#     elif(x - 1) % 3 == 1:
#         print("a",end=".")
#     else:
#         print("@",end=".")
# if i%3 == 0:
#     print(1,end=",")
#
# else:
#     print("@",end=",")



