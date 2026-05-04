# 1. Write a program to check wheather the given number is in between 1 ands 100 or not.
# number = int(input("Enter a number: "))
# if 1 < number < 100:
#     print(f"{number} is between 1 and 100.")
# else:
    # print(f"{number} is not between 1 and 100.")


# 2. Check whether the user input number is even or odd and  display it to user."

# number = int(input("Enter a number: "))    
# if number % 2 == 0:
#     print(f"{number} is an even number.")
# else:
#     print(f"{number} is an odd number.")      
# 
#  3. Write a program that asks the user for a number in the range of 1 to 12. 

    #    The program should display the corresponding month, where 

    #    1=january, 2=february,3=march,4=april,5=may,6=june,7=july,
    #  8=august,9=september,10=october,11=november,12=december. 
    # The program should display an error message if the user enters a number that is outside the range of 1 to 12.

# month_number = int(input("Enter a number between 1-12: "))  
# if month_number == 1:
#     print("January")        
# elif month_number == 2: 
#     print("February")
# elif month_number == 3:
#     print("March")
# elif month_number == 4: 
#     print("April")
# elif month_number == 5:
#     print("May")
# elif month_number == 6:
#     print("June")
# elif month_number == 7:
#     print("July")
# elif month_number == 8:
#     print("August") 
# elif month_number == 9:
#     print("September")  
# elif month_number == 10:
#     print("October")
# elif month_number == 11:
#     print("November")
# elif month_number == 12:
#     print("December")
# else:
#     print("Invalid month number . Please enter a number between 1 and 12.")

#   4. A school has following rules for grading system:

#         a. Below 25 - F

#         b. 25 to 45 - E

#         c. 45 to 50 - D

#         d. 50 to 60 - C

#         e. 60 to 80 - B

#         f. Above 80 - A

#         Ask user to enter marks and print the corresponding grade.


# marks = int(input("enter marks:"))
# if marks <25:
#     print("grade:F")
# elif marks < 45:
#     print("grade:E")    
# elif marks < 50:
#     print("grade:D")
# elif marks < 60:
#     print("grade:C")
# elif marks < 80:
#     print("grade:B")
# else:
#     print("grade:A")

# 5. Write a program to check whether a number is divisible by  7 or not.

# number = int(input("enter a number:"))
# if number % 7 == 0:
#     print(f"{number} is divisible by 7.:)")
# else:
#     print(f"{number} is not divisible by 7.:)")


# 6. Write a program to accept two numbers and mathematical operators and perform operation accordingly.

# Like:
#  Enter First Number: 7 
# Enter Second Number : 9
#  Enter operator : +
#  Your Answer is : 16

# num1 = float(input("enter first number:"))
# num2 = float(input("enter second number:"))
# operator = input("enter operator (+, -, *, /):")
# if operator == "+":
#     result = num1 + num2
# elif operator == "-":
#     result = num1 - num2
# elif operator == "*":
#     result = num1 * num2        
# elif operator == "/":
#     if num2 != 0:
#         result = num1 / num2
#     else:
#         print("Error: Division by zero is not allowed.")
#         result = None
# else:
#     print("Invalid operator. Please enter one of +, -, *, /.")
#     result = None
# if result is not None:
#     print(f"Your answer is: {result}")  

#  7. Write a Python program to check car loan eligibility:
#  Salary >= 50,000 and Credit Score >= 700: "Eligible" Otherwise: "Not Eligible"

# salary = float(input("enter your salary:"))
# credit_score = int(input("enter your credit score:"))
# if salary >+50000 and credit_score >+700:
#     print("eligible for car loan")
# else:
#     print("not eligible for car loan")

#  8. Write a Python program that takes an integer input n n. 
# From given number,check if it is divisible by both 3 and 5, and print "FizzBuzz" 
# if true.If the number is divisible only by 5, print "Buzz." If it is 
#  divisible only by 3, print "Fizz." Finally, if the number is not divisible by either 3 or 5, 
#  print the number itself.

# number = int(input("enter a  number:"))
# if number % 3 == 0 and number % 5 == 0:
#     print("FizzBuzz")       
# elif number % 5 == 0:
#     print("Buzz")
# elif number % 3 == 0:
#     print("Fizz")
# else:
#     print(number)

# 9. Write a Python program that takes a character input and 
# checks whether it is a vowel or consonant.


# character = input("enter a character:")
# if character.lower() in ['a', 'e', 'i', 'o', 'u']:
#     print(f"{character} is a vowel.")   
# else: 
#     print(f"{character} is a consonant.")   
             

# 10. Write a Python program to input marks and determine the grade based on the following conditions:
# 90-100: A
# 80-89: B
# 70-79: C
# Below 70: Fail

# marks = int(input("enter marks:"))
# if 90 <= marks <= 100:
#     print("grade:A")
# elif 80 <= marks < 90:
#     print("grade:B")
# elif 70 <= marks < 80:
#     print("grade:C")    
# else:
#     print("grade:Fail")


# 11. Write a Python program to categorize a person’s age:
# Age < 13: Child
# 13 <= Age <= 19: Teenager
# Age > 19: Adult

# age = int(input("enter your age:"))
# if age < 13:    
#     print("child")
# elif 13 <= age <= 19:
#     print("teenager")
# else:
#     print("adult")

#     12.Write a Python program to check if a given character is uppercase, lowercase, or a digit

# character = input("enter a character:")
# if character.isupper():
#     print(f"{character} is an uppercase letter.")   
# elif character.islower():
#     print(f"{character} is a lowercase letter.")
# elif character.isdigit():
#     print(f"{character} is a digit.")
# else:
#     print(f"{character} is a special character.")       




# 13. Write a Python program that takes a color as input ("Red", "Yellow", "Green") and outputs the corresponding action ("Stop", "Get Ready", "Go").

# color = input("enter a color (Red, Yellow, Green):")
# if color.lower() == "red":
#     print("Stop")
# elif color.lower() == "yellow":
#     print("Get Ready")  
# elif color.lower() == "green":
#     print("Go") 
# else:    print("Invalid color. Please enter Red, Yellow, or Green.")    


# 14. Write a Python program to check eligibility for a job based on age and experience:
# Age > 18 and Experience >= 2 years: Eligible
# Otherwise: Not Eligible

# age = int(input("enter your age:")) 
# experience = int(input("enter your years of experience:"))
# if age > 18 and experience >= 2:
#     print("Eligible for the job.")  
# else:   
#     print("Not eligible for the job.")  


#  15. Write a Python program to give advice based on the temperature:
# Temperature > 30°C: "It's hot, stay hydrated!"
# Temperature between 15-30°C: "Enjoy the weather!"
# Temperature < 15°C: "It's cold, wear warm clothes!"


# temperature = float(input("enter the temperature in Celsius:"))
# if temperature > 30:
#     print("It's hot, stay hydrated!")
# elif 15 <= temperature <= 30:   
#     print("Enjoy the weather!")
# else:
#     print("It's cold, wear warm clothes!")

           
#      16. Write a Python program that takes a menu option ("Pizza", "Burger", "Pasta") and prints its price:
# Pizza: $10
# Burger: $7
# Pasta: $8

# menu_option = input("enter a menu option (Pizza, Burger, Pasta):")
# if menu_option.lower() == "pizza":      
#     print("Price: $10")
# elif menu_option.lower() == "burger":
#     print("Price: $7")
# elif menu_option.lower() == "pasta":
#     print("Price: $8")  
# else:
#     print("Invalid menu option. Please enter Pizza, Burger, or Pasta.")




#     17. Write a Python program to select players based on height:
# Height >= 6 feet: Selected
# Height < 6 feet: Not Selected

# height = float(input("enter your height in feet:"))
# if height >= 6:
#     print("Selected for the team.") 
# else:
#     print("Not selected for the team.")

    
#     18. Write a Python program to check if a person is eligible to watch a movie based on their age:
# Age >= 18: Allowed
# Age < 18: Not Allowed


# age = int(input("enter your age:"))
# if age >= 18:
#     print("Allowed to watch the movie.")
# else:   
#     print("Not allowed to watch the movie.")


        
# 19. Write a Python program to check login credentials:
# Username: "admin", Password: "password123"
# If correct, print "Access Granted"; otherwise, print "Access Denied.    

# username = input("enter username:")
# password = input("enter password:")
# if username == "admin" and password == "password123":   
#     print("Access Granted")
# else:   
#     print("Access Denied")


# 20. Write a Python program that takes a month number (1–12) and outputs the corresponding season:
# 12, 1, 2: "Winter"
# 3, 4, 5: "Spring"
# 6, 7, 8: "Summer"
# 9, 10, 11: "Autumn"

# month_number = int(input("enter a month number (1-12):"))
# if month_number in [1,2,12]:
#     print("Winter")
# elif month_number in [3,4,5]:
#     print("Spring")
# elif month_number in [6,7,8]:
#     print("Summer")
# else:
#     print("Autumn")