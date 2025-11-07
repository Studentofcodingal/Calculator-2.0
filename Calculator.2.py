import time
print("Welcome to the python Calculator remastered")
print("Note: this calculator is more concise")
userinput1 = int(input("Enter the first number : "))
userinput2 = int(input("Enter the second number : "))
userinput3 = int(input("Enter the third number : "))
userinput4 = int(input("Enter the fourth number : "))
choice = int(input("Enter a operation (1.Addition/2.Subtraction/3.Multiplication/4.Division) : "))
if choice == 1:
    sum = userinput1 + userinput2 + userinput3 + userinput4
    time.sleep(1)
    print("Proccessing output.........")
    time.sleep(1)
    print(sum)
if choice == 2:
    sum = userinput1 - userinput2 - userinput3 - userinput4
    time.sleep(1)
    print("Proccessing output.........")
    time.sleep(1)
    print(sum)
if choice == 3:
    sum = userinput1 * userinput2 * userinput3 * userinput4
    time.sleep(1)
    print("Proccessing output.........")
    time.sleep(1)
    print(sum)
if choice == 4:
    sum = userinput1 / userinput2 /  userinput3 / userinput4
    time.sleep(1)
    print("Proccessing output.........")
    time.sleep(1)
    print(sum)