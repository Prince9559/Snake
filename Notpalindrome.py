n=int(input("Enter the Number : "))
c=n
sum=0

while (n>0):
    
    r=n%10
    sum=r+(sum*10)
    n =int(n/10)

if (c==sum):
    
    print("Palindrome Number")
    
else:
    
    print("Not Palindrome Number")
