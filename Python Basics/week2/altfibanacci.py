a=0
b=1
l=0
while a<26:
    if l%2==0:
        print(chr(97+a),end=" ")
    c=a+b
    a=b
    b=c
    l+=1