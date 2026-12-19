#Menu Final Project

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
    print("2. if-else Statements")
    print("3. if-elif-else Statements ")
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

#For Print Section

def Print_Program():
    while True:
        Print_Menu()
        choice = int(input("\nInput a Choice You Want ===>  "))
        
        
        if choice == 1:
            print(" \nHello World ")
        
        elif choice == 2:
            print("\nWelcome To Python Fundamental System")
            print("\nWhere Learning Code is Fun")
            
        elif choice == 3:
            name = "Zeus"
            print (f' \nI am {name} and I am a boy')
        
        elif choice == 4:
            break
        
        else:
            print("\nINVALID CHOICE TRY AGAIN")
            

#For Variables Section

def Variables_Program():
    while True:
        Variable_Menu()
        choice = int(input("\nInput a Choice You Want ===>  "))
        
        
        if choice == 1:
            name = "Python"
            print("\nLanguage", name)
        
        elif choice == 2:
            age = 21
            print("\nI am", age, "Years Old")
            
        elif choice == 3:
            name = "Kyle"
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
            age = int(input("Enter Valid Age.  "))

            if age >= 18:
                print("You are a fully fledge adult")
            
        
        elif choice == 2:
            age = int(input("Enter Valid Age.  "))
            
            if age >= 18:
                print("You are a fully fledge adult")
            
            else:
                print("You are a adolecent")
            

            
        elif choice == 3:
            
            grade = int(input("Enter Valid Grade.  "))
            
            if grade >= 90:
                print("You are an outstanding Student")
                
            elif grade >= 85:
                ("You are a Good Students")
            
            elif grade >= 75:
                ("You Barely Passed, Do Better")
            
            else:
                print("You Have Failed")
        
        
        elif choice == 4:
            break
                
        else:
            print("\nINVALID CHOICE TRY AGAIN")
