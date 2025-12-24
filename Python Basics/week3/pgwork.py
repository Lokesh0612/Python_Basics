count1 =0
count2 =0
count3 =0
for i in range(10,101):

    if i % 6== 0 and i % 9 == 0:
        print(i)
        count1+=1
    if i%6==0:
        count2+=1
    if i%9==0:
        count3+=1
print(count1,count2,count3)
