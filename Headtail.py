import random
h=0
t=0
for i in range(10000):
    x=random.randint(0,1)
    if(x==0):
        h=h+1
    else:
        t=t+1
print("Heads:",(h/(h+t))*100)
print("Tails:",(t/(h+t))*100)
