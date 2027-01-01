
# A while loop repeatedly executes a block of code as long as the given condition is True.


# while condition:
#     # statments
#     increment/decrement
    


# i = 1

# while i <= 5:
#     print(i)
#     i += 1
    
   
   
    
# i = 1
# while i <= 50:
#         print(i)
        
#         i+= 1
  
  
        
        
# i = 20
# while i >= 1:
#     print(i)
#     i -= 1




# num = int(input("Enter a number: "))

# i = 1

# while i <= 10:
#     print(num, "x", i, "=", num * i)
#     i += 1
    
    
    
    
    
# i = 1
# total = 0
    
# while i <= 10:
#         total = i + total
#         i += 1
        
#         print("Total: ", total)





# i = 1
# while i <= 10:
#     if i == 5:
#         break

#     print(i)
#     i += 1
    
    
    
    
    
    
# i = 0

# while i < 5:
#     i += 1

#     if i == 3:
#         continue

#     print(i)
    
    
   
    
    





# num = int(input("Enter number: "))

# count = 0

# while num > 0:
#     count += 1
#     num = num // 10

# print("Total digits:", count)



# num = int(input("Enter number: "))

# original = num
# reverse = 0

# while num > 0:
#     digit = num % 10
#     reverse = reverse * 10 + digit
#     num = num // 10

# if original == reverse:
#     print("Palindrome Number")
# else:
#     print("Not Palindrome")
    
    
    
    
    
num = int(input("Enter number: "))

reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

print("Reverse:", reverse)