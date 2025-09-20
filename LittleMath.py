import Modules

CGREEN = '\033[92m'
CRED = '\033[91m'
CEND = '\033[0m'

def FirstMessage():
    
    print(CGREEN)
    print("What do you want to do ?")
    print("""
    Please choose a number
        1. Sum two numbers
        2. Sub two numbers
        3. Multiple two numbers
        4. Divide two numbers
        5. Enter 'X' or '5' to Exit
        """+CEND)
    
    
print("Welcome to mini Calculator...")
FirstMessage()



while True:
    FirstMessage()
    entry = input(">>> ")
    try :
        if (entry.lower() == "x") or int(entry) == 5:
            break
        else:
            if entry.isnumeric() and 1 < float(entry) < 5:
                number1 = input("Enter first number : ")
                number2 = input("Enter second number ")
                if number1.isnumeric() and number2.isnumeric() and int(entry) < 5:
                    number1 = float(number1)
                    number2 = float(number2)
                    match float(entry):
                        case 1:
                            print(f"Sum of {number1} + {number2} = ",Modules.Sum(number1,number2))
                        case 2:
                            print(f"Sub of {number1} - {number2} = ",Modules.Sub(number1,number2))
                        case 3:
                            print(f"Mul of {number1} * {number2} = ",Modules.Mul(number1,number2))
                        case 4:
                            if number1 > 0 and number2 > 0:
                                print(f"Div of {number1} / {number2} = ",Modules.Div(number1,number2))
                            else:
                                print(CRED + "Please enter bigger than Zero '0' number to divide"+CEND)
            else:
                print(CRED + "Please use 1 to 4 number and other are not work" + CEND)
                            

                    
    except Exception as error:
        print(error)