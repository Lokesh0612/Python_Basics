# a = int(input())
# b = int(input())
# c=0
# for i in range(a+1,b):
#     if(i%2==0):
#         if c%2==0:
#             print(i)
#         c+=1
#
#


n=int(input())
for i in range(1,n+1):
    for j in range(1,n+1):

        if(i*j==18):
            print(i,end=" ")