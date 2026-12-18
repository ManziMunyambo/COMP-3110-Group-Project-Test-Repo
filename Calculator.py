def calculator():
    print("\n --- Python Calculator ---")
    print("\nOperations: +, - , *, /\n")
    print("\nEnter 'q' to quit\n")

    #calculator loop
    while True:
        operations = ["+", "-", "*", "/"]
        
        #user chooses the operation
        print("\nHere are the available operations:\n")
        for operation in operations:
            print(f"{operation} ")

        op = input("\nPlease choose an operation (or 'q' to quit) -> ").strip().lower()

        #end calculator
        if op == 'q':
            print("\nSee ya\n")
            break

        #invalid input
        if op not in operations:
            print("\nInvalid choice. Please try again")
            continue 


        #get numbers from the user
        try:
            num1 = int(input("\nPlease enter the first number -> "))
            num2 = int(input("\nPlease enter the second number -> "))
        except ValueError:
            print("\nInvalid values. Please enter actual numbers")
            continue 

        #perform the operations. If else tree
        if op == "+":
            result = num1 + num2
        elif op == "-":
            result = num1 - num2
        elif op == "*":
            result = num1 * num2
        elif op == "/":
            if num2 == 0:
                print("\nDIVIDE BY 0 ERROR")
                continue
            else:
                result = num1 / num2 

        #show the result
        print(f"\n{num1} {op} {num2} = {result}\n")



#run the calculator
if __name__ == "__main__":
    calculator()