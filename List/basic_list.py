marks=[3,5,6,"Harry",True]

# print(marks)
# print(type(marks))

# print(marks[0])
# print(marks[1])
# print(marks[2])

print(marks[-3]) #Nagative index

print(marks[len(marks)-3]) #Positive index

print(marks[5-3]) #Positive index

print(marks[2]) #Positive index


# pta karne ke liye 7 hain ki nahi list me

if 7 in marks:
    print("Yes")
else:
    print("No")


# same thing applies for string as well

if "Ha" in "Harry":
    
    print("Yes")   
    
    
print(marks)

print(marks[1:-1])
print(marks[1:4:2])
print(marks[::-1])    


     
