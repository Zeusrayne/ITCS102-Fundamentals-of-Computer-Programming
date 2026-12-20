def main():
    while True:
        print("\n====================================")
        print("\tPYTHON FUNDAMENTALS SYSTEM")
        print("\n====================================")
        print("1. Print Statements")
        print("2. Variables")
        print("3. Operators")
        print("4. Conditionals")
        print("5. Loops")
        print("6. Lists")
        print("7. Functions")
        print("8. Exit System")
        print("=======================================")
        
        
        
        
        choice = int(input("\nSelect a Topic of your Choice =======>   "))
        
        if choice == 1:
            Print_Program()
        elif choice == 2:
            Variables_Program()
        elif choice == 3:
            Operators_Program()
        elif choice == 4:
            Conditionals_Program()  
        elif choice == 5:
            Loops_Program()
        elif choice == 6:
            Lists_Program()
        elif choice == 7:
            Functions_Program() 
        elif choice == 8:
            print("\nThank you for Testing PYTHON FUNDAMENTALS SYSTEM")
            break
        
# Menus For Each Programs

def Print_Menu():
    print("\n=======PRINT STATEMENTS========")
    print("1. Hello World ")
    print("2. Printing Multiple Lines ")
    print("3. Printing With Variables ")
    print("4. Back To Menu ")

def Variable_Menu():
    print("\n=======VARIABLES========")
    print("1. String Variable")
    print("2. Integer Variable ")
    print("3. Multiple Variables ")
    print("4. Back To Menu ")
    
def Operators_Menu():
    print("\n=======OPERATORS========")
    print("1. Arithmethic Operators ")
    print("2. Comparison Operators")
    print("3. Logical Operators")
    print("4. Back To Menu ")
    
def Conditionals_Menu():
    print("\n=======CONDITIONALS========")
    print("1. if Statements ")
    print("2. if else Statements")
    print("3. if elif else Statements ")
    print("4. Back To Menu ")
    
def Loops_Menu():
    print("\n=======LOOPS========")
    print("1. For LOOPS")
    print("2. While LOOPS ")
    print("3. Break Statements ")
    print("4. Continue Statements")
    print("5. Back To Menu ")
    
def List_Menu():
    print("\n=======LISTS=======")
    print("1. Display List ")
    print("2. Append an item ")
    print("3. Remove an item")
    print("4. Back To Menu ")
    
def Function_Menu():
    print("\n=======FUNCTIONS========")
    print("1. Simple Functions")
    print("2. Functions with Parameters/Limits ")
    print("3. Functions with Return ")
    print("4. Back To Menu ")
    

#Functions For The Menus

#Print Section

def Print_Program():
    while True:
        Print_Menu()
        choice = int(input("\nInput a Choice You Want ===>  "))
        
        
        if choice == 1:
            print(" \nHello World ")
        
        elif choice == 2:
            print("\nHello World")
            print("\nThis is my First Code")
            print("\nI have enjoyed doing this")
            
        elif choice == 3:
            name = "Zeus"
            print ("\nI am", name, "and I am a Good Student")
        
        elif choice == 4:
            break
        
        else:
            print("\nINVALID CHOICE TRY AGAIN")
            

#Variables Section

def Variables_Program():
    while True:
        Variable_Menu()
        choice = int(input("\nInput a Choice You Want ===>  "))
        
        
        if choice == 1:
            name = "Zeus"
            print("\nMy name is", name)
            print("\n This creates a variable named name and assigns it the value Zeus. The print statement displays the message My name is Zeus on the screen. The slash n adds a new line before displaying the message.")
        
        elif choice == 2:
            age = 21
            print("\nI am", age, "Years Old")
            print("\n This code uses an integer variable named age to store the number 21. It then displays the age on the screen using the print() function. Since 21 is a whole number, it is considered an integer data type in Python.")

            
        elif choice == 3:
            name = "Zeus"
            age = 21
            bday = "January 15"
            
            print("\nI am ", name)
            print("\nI am ",age, "Years old")
            print("\nMy birthday is", bday)
            
        
        elif choice == 4:
            break
        
        else:
            print("\nINVALID CHOICE TRY AGAIN")
            
            
#Operators

def Operators_Program():
    while True:
        Operators_Menu()
        choice = int(input("\nInput a Choice You Want ===>  "))
        
        
        if choice == 1:
            a = 2
            b = 9
            
            print(a + b, "Addition of Variables")
            print(a - b, "Subtraction of Variables")
            print(a * b, "Multiplying of Variables")
            print(a / b, "Basic Division of Variables")
            
            
        elif choice == 2:
            a = 2
            b = 9
            
            print(b > a)
            print(a < b)
            print(a == a)
            print(b == b)
        
        elif choice == 3:
            
            age = 21
            
            print("Age >= 21 and Age <= 25", age >= 21 and age <= 25)
            print("Age < 21 or Age > 25", age < 21 or age > 25)
            print("Not 21 == 21", age != 21) #not or != works
        
        
        elif choice == 4:
            break
        
        else:
            print("\nINVALID CHOICE TRY AGAIN")
    
            
            
#Conditionals


def Conditionals_Program():
    while True:
        Conditionals_Menu()
        choice = int(input("\nInput a Choice You Want ===>  "))
        
        
        if choice == 1:
            age = int(input("Enter Your Age:  "))

            if age >= 18:
                print("You are Eligible")
                print("\n This uses an if statement to check the user's age. The input() function asks the user to enter their age, while int() converts the input into a number. If the age is 18 or above, the program displays You are Eligible.")
        
        elif == 2:
            
            age = int(input("Enter a Valid Age:  "))
    
            if age >= 18:
                print("You are an adult")
            
            else:
                print("You are a Minor")
                print("\n This uses if-else statements to determine whether the user is an adult or a minor based on their age. The program asks the user to enter their age. If the age is 18 or above, it displays You are an adult. Otherwise, it displays You are a Minor.")
            
               
        elif choice == 3:
            score = int(input("Enter Your Score in Exam: "))
            
            if score == 100:
                print("Congrats you got a perfect score")
                
            elif score >= 85:
                ("Congrats you got a high Score")
            
            elif score >= 75:
                ("Congrats you Passed")
            
            else:
                print("You Have Failed")
                print("\n This uses if-elif-else statements to evaluate the user's exam score. The program asks the user to enter their score and checks which condition matches. If the score is 100, it displays a perfect score message. If the score is 85 or above, it displays a high score message. If the score is 75 or above, it displays a passing message. Otherwise, it displays a failed message.")
        
        
        elif choice == 4:
            break
                
        else:
            print("\nINVALID CHOICE TRY AGAIN")

#Loops
def loops_Program():
    while True:
        loops_Menu()
        choice = int(input("\nInput a Choice You Want ===>  "))
        
        if choice == 1:
            for numbers in range (0,10):
                print(numbers)

            print("\n this uses a for loop to repeat a task multiple times. The range(0,10) makes the loop start at 0 and continue up to 9. The print(numbers) displays each number one by one until the loop finishes.")
        
        elif choice == 2:
            number = 1
            
            while number <= 10:
                print(number)
                number = number + 1

            print("\n this uses a while loop to repeatedly display numbers from 1 to 10. The loop continues as long as the number is less than or equal to 10. The number = number + 1 increases the value by 1 after each repetition until the condition becomes false and the loop stops.")
                
        elif choice == 3:
            for number in range (0,10):
                print(number)
                if number == 10:
                    break

            print("\n This uses a for loop to display numbers from 0 to 10. The if statement checks if the number reaches 10. Once the condition is true, the break statement immediately stops the loop.")
        
        elif choice == 4:
            for number in range (0,11):
                print(number)
                if number == 5:
                    continue

            print("\n This uses a for loop to display numbers from 0 to 10. The if statement checks if the number is equal to 5. When the condition is true, the continue statement skips the remaining part of the current loop and moves to the next repetition. Unlike break, it does not stop the entire loop.")
                
        elif choice == 5:
            break
                        
        else:
            print("\nINVALID CHOICE TRY AGAIN")
