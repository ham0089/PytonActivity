# Custom Exception
class EmptyListError(Exception):
    pass


def get_numeric_input(prompt):
    """Safely get an integer or float from user"""
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("Invalid input! Please enter a numeric value.")


# 1. INPUT AND STORE DATA

numbers = []

while True:
    try:
        count = int(input("Enter number of elements: "))
        if count <= 0:
            raise ValueError
        break
    except ValueError:
        print("Please enter a valid positive integer.")

i = 1
while i <= count:
    try:
        num = float(input(f"Enter number {i}: "))
        numbers.append(num)
        i += 1
    except ValueError:
        print("Invalid input! Please enter a numeric value.")

# MAIN PROGRAM LOOP

while True:
    try:
        print("\n----------------------------------------")
        print("Number List:")
        print(numbers)
        print("----------------------------------------")
        print("Choose an action:")
        print("1 - Calculate sum and average")
        print("2 - Divide two numbers")
        print("3 - Access element by index")
        print("4 - Add a new number")

        choice = int(input("Enter your choice: "))

        if not numbers:
            raise EmptyListError("The list is empty. Operation cannot be performed.")


        # OPTION 1: SUM & AVERAGE

        if choice == 1:
            total = sum(numbers)
            average = total / len(numbers)
            print(f"Sum: {total}")
            print(f"Average: {average}")

        # OPTION 2: DIVISION
     
        elif choice == 2:
            num_index = int(input("Enter index of numerator: "))
            den_index = int(input("Enter index of denominator: "))

            result = numbers[num_index] / numbers[den_index]
            print(f"Result: {result}")

        # OPTION 3: ACCESS ELEMENT
        
        elif choice == 3:
            index = int(input("Enter index to access: "))
            print(f"Element at index {index}: {numbers[index]}")

        
        # OPTION 4: ADD NEW NUMBER
        
        elif choice == 4:
            new_num = get_numeric_input("Enter new number: ")
            numbers.append(new_num)
            print("Number added successfully!")

        else:
            print("Invalid menu choice!")

    except ValueError:
        print("Error: Invalid input!")
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed!")
    except IndexError:
        print("Error: Index out of range!")
    except EmptyListError as e:
        print(f"Error: {e}")
    finally:
        print("----------------------------------------")
        print("Updated Number List:")
        print(numbers)
        print("----------------------------------------")

   
    # CONTINUE OR EXIT
    
    cont = input("Do you want to continue? (yes/no): ").lower()
    if cont != "yes":
        print("Program terminated!")
        break
