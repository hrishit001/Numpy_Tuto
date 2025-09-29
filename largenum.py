import random
sent="V"
for i in range(100000):
 x = random.random()
 
 
 if(sent[-1]=="V"):

  if(x<=0.13):
    sent=sent+"V"
  else:
    sent=sent+"C"

 else:

    if(x<=0.33):
        sent=sent+"C"
    else:
        sent=sent+"V"
        
print(sent)
x=0
y=0
Length=len(sent)
for i in range(Length-1):
    if(sent[i]=="V"):
        x=x+1
    else:
        y=y+1
print("Probability of vowel:",(x/Length)*100)
print("Probability of consonant:",(y/Length)*100)
        
    
