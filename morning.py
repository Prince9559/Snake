def validate_time():
    
 hour=int(input("Enter the hour : "))
 minute=int(input("Enter the minute : "))
 second=int(input("Enter the second : "))
 
 if hour < 0 or hour > 23:
     
     print("Hour is error ! ")
     return
 
 if minute < 0 or minute > 59:
     
     print("Minute is error ! ")
     return
 
 if second < 0 or second > 59:
     
     print("Second is error ! ")
     return
 
 print(f"Time is Correct : {hour:02}:{minute:02}:{second:02}")  
 
 if (hour>=13):
     
     print(f"Time is Correct : {hour-12:02}:{minute:02}:{second:02} PM ")
     return
 
 if (hour<=11):
    
    print(f"Time is Correct : {hour:02}:{minute:02}:{second:02} AM ")
    return

 if (hour==12):
    
    print(f"Time is Correct : {hour:02}:{minute:02}:{second:02} PM ")
    
    
validate_time()
    