# PYTHON INTERACTIVE MENU PROGRAM
# Final project

def main():
    while True:
        print("\n====================================")
        print("\tPython Interactive Menu Program")
        print("====================================")
        print("1. Print Statements")
        print("2. Variables")
        print("3. Operators")
        print("4. Conditionals")
        print("5. Loops")
        print("6. Lists")
        print("7. Functions")
        print("8. Exit System")
        print("====================================")

        try:
            option = int(input("\nChoose a Topic ===> "))

            if option == 1:
                print_program()
            elif option == 2:
                variable_program()
            elif option == 3:
                operator_program()
            elif option == 4:
                conditional_program()
            elif option == 5:
                loop_program()
            elif option == 6:
                list_program()
            elif option == 7:
                function_program()
            elif option == 8:
                print("\nThank you for using Python Interactive Menu Program!")
                break
            else:
                print("\nInvalid Choice. Please Try Again.")

        except ValueError:
            print("\nPlease Enter a Valid Number.")


# PRINT STATEMENTS

def print_program():
    while True:
        print("\n======= PRINT STATEMENTS =======")
        print("1. Hello World")
        print("2. Multiple Lines")
        print("3. Using Variables")
        print("4. Escape Characters")
        print("5. Back to Main Menu")

        option = input("\nSelect an Option ===> ")

        if option == "1":
            print("\nHello World!")

            print("\nThe print() function displays text or information on the screen.")
            print("\nThe text inside the quotation marks is the message that Python will show.")
            print("\nThe parentheses contain the information that needs to be displayed.")

        elif option == "2":
            print("\nWelcome to Python!")
            print("Learn the Basics of Programming")
            print("Practice Makes Progress!")

            print("\nMultiple print() functions can be used to display several messages.")
            print("\nEach print() function automatically moves the next output to a new line.")
            print("\nThe program executes each print command in order.")

        elif option == "3":
            student = "Zeus"
            print(f"\nMy name is {student}.")

            print("\nA variable can be used inside a print statement to display stored information.")
            print("\nThe variable student contains the text Zeus.")
            print("\nThe letter f before the quotation marks creates an f-string.")
            print("\nThe curly brackets allow Python to insert the variable's value into the sentence.")

        elif option == "4":
            print("\nPython\nProgramming")
            print("Python\tProgramming")
            print("Python\\Code")
            print("It's Python")

            print("\nEscape characters are special symbols that change how text is displayed.")
            print("\nThe \\n character moves the next text to another line.")
            print("\nThe \\t character adds a tab space between words.")
            print("\nThe \\\\ character displays a backslash.")
            print("\nEscape characters help organize and format displayed text.")

        elif option == "5":
            break

        else:
            print("\nInvalid Option!")


# VARIABLES

def variable_program():
    while True:
        print("\n======= VARIABLES =======")
        print("1. String Variable")
        print("2. Integer Variable")
        print("3. Multiple Variables")
        print("4. Back to Main Menu")

        option = input("\nSelect an Option ===> ")

        if option == "1":
            subject = "Programming"
            print("\nSubject:", subject)

            print("\nA string variable holds text or characters.")
            print("\nThe variable subject contains the word Programming.")
            print("\nQuotation marks indicate that the stored value is a string.")
            print("\nThe equal sign assigns the text to the variable.")

        elif option == "2":
            year = 2026
            print("\nCurrent Year:", year)

            print("\nAn integer variable stores numbers without decimal values.")
            print("\nThe variable year contains the number 2026.")
            print("\nNumbers assigned without quotation marks are treated as numeric values.")
            print("\nThe print() function displays the variable's contents.")

        elif option == "3":
            student_name = "Zeus"
            student_age = 18
            student_score = 92

            print("\nStudent:", student_name)
            print("Age:", student_age)
            print("Score:", student_score)

            print("\nMultiple variables allow a program to store different information.")
            print("\nThe student_name variable contains text.")
            print("\nThe student_age variable stores a whole number.")
            print("\nThe student_score variable contains the student's numerical score.")
            print("\nEach variable has its own identifier and assigned value.")

        elif option == "4":
            break

        else:
            print("\nInvalid Option!")


# OPERATORS

def operator_program():
    while True:
        print("\n======= OPERATORS =======")
        print("1. Arithmetic Operators")
        print("2. Comparison Operators")
        print("3. Logical Operators")
        print("4. Back to Main Menu")

        option = input("\nSelect an Option ===> ")

        if option == "1":
            first = 12
            second = 5

            print("\nAddition:", first + second)
            print("Subtraction:", first - second)
            print("Multiplication:", first * second)
            print("Division:", first / second)
            print("Modulo:", first % second)
            print("Floor Division:", first // second)

            print("\nArithmetic operators perform mathematical calculations.")
            print("\nThe + symbol combines two values through addition.")
            print("\nThe - symbol finds the difference between two values.")
            print("\nThe * symbol multiplies the given numbers.")
            print("\nThe / symbol divides one number by another.")
            print("\nThe % symbol returns the remainder of a division.")
            print("\nThe // symbol performs division and rounds the result down.")

        elif option == "2":
            first = 12
            second = 8

            print("\nFirst is greater:", first > second)
            print("First is smaller:", first < second)
            print("Values are equal:", first == second)

            print("\nComparison operators determine the relationship between two values.")
            print("\nThe > symbol checks whether the first value is greater.")
            print("\nThe < symbol checks whether the first value is smaller.")
            print("\nThe == symbol determines whether both values are equal.")
            print("\nThe results of these comparisons are either True or False.")

        elif option == "3":
            temperature = 25

            print("\nTemperature is between 20 and 30:",
                  temperature >= 20 and temperature <= 30)

            print("Temperature is below 20 or above 30:",
                  temperature < 20 or temperature > 30)

            print("Temperature is not 25:", temperature != 25)

            print("\nLogical operators combine conditions to produce a result.")
            print("\nThe and operator requires both conditions to be True.")
            print("\nThe or operator only needs one condition to be True.")
            print("\nThe != symbol checks whether two values are not equal.")

        elif option == "4":
            break

        else:
            print("\nInvalid Option!")


# CONDITIONALS

def conditional_program():
    while True:
        print("\n======= CONDITIONALS =======")
        print("1. If Statement")
        print("2. If-Else Statement")
        print("3. If-Elif-Else Statement")
        print("4. Back to Main Menu")

        option = input("\nSelect an Option ===> ")

        if option == "1":
            user_age = int(input("\nEnter your age: "))

            if user_age >= 18:
                print("You are qualified as an adult.")

            print("\nAn if statement allows Python to make a decision based on a condition.")
            print("\nThe input() function receives the age entered by the user.")
            print("\nThe int() function converts the entered value into a whole number.")
            print("\nThe >= operator checks if the age is 18 or higher.")
            print("\nThe message appears only when the condition is True.")

        elif option == "2":
            user_age = int(input("\nEnter your age: "))

            if user_age >= 18:
                print("You are an adult.")
            else:
                print("You are still a minor.")

            print("\nThe if-else statement provides two possible outcomes.")
            print("\nPython first evaluates the condition inside the if statement.")
            print("\nWhen the condition is True, the if block is executed.")
            print("\nWhen the condition is False, the else block runs instead.")
            print("\nOnly one of the two blocks will execute.")

        elif option == "3":
            exam_result = int(input("\nEnter your exam score: "))

            if exam_result == 100:
                print("Excellent! You got a perfect score.")

            elif exam_result >= 85:
                print("Great job! You received a high score.")

            elif exam_result >= 75:
                print("Congratulations! You passed the exam.")

            else:
                print("You failed the exam.")

            print("\nThe if-elif-else structure checks multiple conditions.")
            print("\nThe if statement evaluates the first condition.")
            print("\nThe elif keyword checks another condition if the previous one is False.")
            print("\nThe else block provides the final result when none of the conditions are met.")
            print("\nPython evaluates each condition from top to bottom and executes the first matching block.")

        elif option == "4":
            break

        else:
            print("\nInvalid Option!")


# LOOPS

def loop_program():
    while True:
        print("\n======= LOOPS =======")
        print("1. For Loop")
        print("2. While Loop")
        print("3. Break Statement")
        print("4. Continue Statement")
        print("5. Back to Main Menu")

        option = input("\nSelect an Option ===> ")

        if option == "1":
            for count in range(1, 6):
                print(count)

            print("\nA for loop repeats instructions for every value in a sequence.")
            print("\nThe count variable receives the current number during each repetition.")
            print("\nThe range(1,6) generates numbers beginning at 1 and ending at 5.")
            print("\nThe number 6 is excluded because range() stops before its ending value.")
            print("\nThe print() function displays each number produced by the loop.")

        elif option == "2":
            counter = 1

            while counter <= 5:
                print(counter)
                counter += 1

            print("\nA while loop repeats a set of instructions while a condition remains True.")
            print("\nThe counter variable begins with the value 1.")
            print("\nThe <= operator checks whether the counter is still 5 or below.")
            print("\nThe counter += 1 statement increases the value by one after each repetition.")
            print("\nThe loop ends once the condition becomes False.")

        elif option == "3":
            for item in range(1, 11):
                print(item)

                if item == 5:
                    break

            print("\nThe break statement is used to end a loop immediately.")
            print("\nThe for loop generates numbers starting from 1.")
            print("\nThe if statement checks whether the current value reaches 5.")
            print("\nOnce the condition becomes True, break terminates the loop.")
            print("\nThe remaining numbers are no longer processed.")

        elif option == "4":
            for item in range(1, 11):
                if item == 5:
                    continue

                print(item)

            print("\nThe continue statement skips the current repetition of a loop.")
            print("\nThe loop processes numbers from 1 to 10.")
            print("\nThe if statement checks whether the current number is 5.")
            print("\nWhen the condition is True, continue skips the print instruction.")
            print("\nThe loop then proceeds with the next number instead of ending completely.")

        elif option == "5":
            break

        else:
            print("\nInvalid Option!")


# LISTS

def list_program():
    favorite_foods = ["Pizza", "Burger", "Pasta"]

    while True:
        print("\n======= LISTS =======")
        print("1. Display List")
        print("2. Add an Item")
        print("3. Remove an Item")
        print("4. Back to Main Menu")

        option = input("\nSelect an Option ===> ")

        if option == "1":
            print("\nFavorite Foods:", favorite_foods)

            print("\nA list is used to store multiple values in one variable.")
            print("\nSquare brackets are used to create a list.")
            print("\nCommas separate each item stored inside the list.")
            print("\nThe print() function displays all the elements.")

        elif option == "2":
            new_food = input("\nEnter a food to add: ")
            favorite_foods.append(new_food)

            print("\nUpdated List:", favorite_foods)

            print("\nThe input() function collects a new item from the user.")
            print("\nThe new_food variable stores the entered information.")
            print("\nThe append() method places the new item at the end of the list.")
            print("\nThe updated list is displayed after adding the item.")

        elif option == "3":
            print("\nAvailable Foods:", favorite_foods)
            remove_food = input("\nEnter a food to remove: ")

            if remove_food in favorite_foods:
                favorite_foods.remove(remove_food)
                print("\nItem successfully removed.")
            else:
                print("\nItem not found in the list.")

            print("\nThe remove_food variable holds the item entered by the user.")
            print("\nThe in keyword checks whether the item exists in the list.")
            print("\nThe remove() method deletes the matching item.")
            print("\nIf the item does not exist, the else block displays a message.")
            print("\nThe program checks the list before attempting to remove an item.")

        elif option == "4":
            break

        else:
            print("\nInvalid Option!")


# FUNCTIONS

def function_program():
    while True:
        print("\n======= FUNCTIONS =======")
        print("1. Simple Function")
        print("2. Function with Parameter")
        print("3. Function with Return Value")
        print("4. Back to Main Menu")

        option = input("\nSelect an Option ===> ")

        if option == "1":
            def welcome():
                print("\nWelcome to the Python Learning System!")

            welcome()

            print("\nA function is a reusable block of code that performs a specific task.")
            print("\nThe def keyword is used to create a function.")
            print("\nThe name welcome identifies the function.")
            print("\nEmpty parentheses mean that no additional information is needed.")
            print("\nCalling welcome() executes the instructions inside the function.")

        elif option == "2":
            def introduce(person):
                print("\nHello,", person)

            visitor = input("\nEnter your name: ")
            introduce(visitor)

            print("\nA parameter allows a function to receive information.")
            print("\nThe person parameter accepts the value passed to the function.")
            print("\nThe visitor variable stores the name entered by the user.")
            print("\nThe introduce(visitor) statement calls the function and sends the name as an argument.")
            print("\nThe function then displays a greeting using the received information.")

        elif option == "3":
            def multiply(x, y):
                return x * y

            value_one = int(input("\nEnter the first number: "))
            value_two = int(input("Enter the second number: "))

            answer = multiply(value_one, value_two)

            print("\nProduct:", answer)

            print("\nA function with a return value sends its result back to the caller.")
            print("\nThe multiply function accepts two parameters named x and y.")
            print("\nThe return keyword sends the multiplication result back.")
            print("\nThe value_one and value_two variables store the numbers entered by the user.")
            print("\nThe multiply() function receives both numbers and calculates their product.")
            print("\nThe answer variable stores the returned result.")
            print("\nThe print() function displays the final answer.")

        elif option == "4":
            break

        else:
            print("\nInvalid Option!")


# RUN THE PROGRAM
# tapos naaa!!!!

main()
