print("Welcome to Daily Life Problem Solver Toolkit\n")


while True:
    print()
    print("1. Calculate sum of two numbers")
    print("2. Check even or odd")
    print("3. Find maximum of three numbers")

    num = int(input("\nEnter choice: "))
    if num == 1 :
        num_1 = int(input("Enter 1st number: "))
        num_2 = int(input("Enter 2nd number: "))
        sum = num_1 + num_2
        print("Summation is : ",sum)
        
    
    if num == 2 :
        num_3 = int(input("Enter a number: "))
        if num_3 %2 == 0:
            print(f"{num_3} is an even number")
        else:
            print(f"{num_3} is an odd number")
    
    
    if num == 3:
        num_4 = int(input("Enter 1st number: "))
        num_5 = int(input("Enter 2nd number: "))
        num_6 = int(input("Enter 3rd number: "))
        if num_4 > (num_5 and num_6):
            print(f"{num_4} is the largest number.")
        elif num_5 > (num_4 and num_6):
            print(f"{num_5} is the largest number. ")
        else:
            print(f"{num_6} is the largest number. ")
    
    again = input("Do you want to solve another problem (yes/no): ")
    if again == "no":
        break
    elif again == "yes":
        continue



