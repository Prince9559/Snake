# def average(a=9, b=1):
    
#     print("The average is ", (a+b)/2)
    
#     average(5)  
    
def average(*numbers):
    
    # print(type(numbers))
    
    sum=0
    
    for i in numbers:
        
        sum=sum+i
        
        # print("Average is",sum / len(numbers))
        # return 7
        return sum/len(numbers)
    

c=average(5,6,7,1)
print(c)