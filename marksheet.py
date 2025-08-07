marksheet=int(input("Enter the marksheet number : "))

if marksheet < 0 or marksheet > 100:
    
    print("Invalid number !")
 
elif marksheet >= 80:
    
    print("Grade : A")
    
elif marksheet>=70:
    
    print("Grade : B")
    
elif marksheet >=60:
    
    print("Grade : C")
    
elif marksheet >=50:
    
    print("Grade : D")
    
else:
    
    print("Fail")                  