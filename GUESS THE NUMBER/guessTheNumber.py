import random as r
x=r.randrange(100)
print("Computer has Generated a value : ")
print("You Have 7 Choices !! ")
print("Gauss the number (1-100)")
c=0
while c<7:
    print("Gauss the number : ")
    a=int(input())
    if(a==x):
        print("Gaussed  number Correctly   !! YOU WON !!  ")
        print("Gaussed at",c+1," try....")
        break
    else:
        print("Gaussed number is incorrect !! TRY AGAIN !!  ")
    c+=1
    if(x<a  and  x!=a):
        print("Number is Lower than --",a)
    if(x>a  and  x!=a):
        print("Number is Higher than --",a)
if(c==7):
    print("Choices are OVER !!  ")
    print("THE NUMBER IS: ",x)
        
