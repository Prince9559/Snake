def average(*numbers):
    
    sum=0
    
    for i in numbers:
        
     sum=sum+i
        
    # print("Average is : ",sum/len(numbers))
    
    # return statement hain
    return sum/len(numbers)
        
c=average(5,6,8)     
print(c)   