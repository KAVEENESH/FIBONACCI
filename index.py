a=int(input("fibanocci series till "))
b,c=0,1
if b<=a:
 for d in range(a):
    print(b)
    b,c=c,b+c 