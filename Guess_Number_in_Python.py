import random
secert=random.randint(1,101)
atmp=0
max_atmps=10
while atmp<max_atmps:
    a =int(input("enter: "))
    atmp+=1
    if secert == a:
        print("correct! yes you win.")
        break
    elif secert >= a:
        print("you're answer lessthan my secert")
    else:
        print("you're answer greaterthan my secert") 
if secert!=a:
    print("chance ledhu")