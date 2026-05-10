secret_pin = "2345"
MoMo_Balance = 100.00
pin_attempts = 0

def MoMo_prompt():
    user_input_1 = input("1) Transfer Money \n 2) MomoPay&Pay Bills \n 3) Airtime&Bundles \n 4) Allow Cash Out \n 5) Financial \n 6) My Account \n Select an option: ")
    if user_input_1 == "6":
        print("\n")
        user_input_2 = input(" 1) Check Balance \n 2) Allow Cash Out \n 3) My Approvals \n 4) Report Fraud \n 5) Statements \n 0 Go Back \n Please select an option: ")
        if user_input_2 == "1":
            pin_input = input("Fee is 0.00. Please Enter your secret pin to check balance: ")
           
            while pin_attempts < 3:
                if pin_input == secret_pin:
                    print(f"Pin accepted. Your current balance is {MoMo_Balance}.")
                    break
                else:
                    print("Incorrect pin. Please try again.")
                    pin_attempts += 1
                    pin_input = input("Please enter your secret pin: ")
            else:
                print("Too many incorrect attempts. Please try again later.")
        else:
            user_input_2 = input("Invalid input. Please select option 1 to check balance: ")

            if user_input_2 == "1":
                pin_input = input("Fee is 0.00. Please Enter your secret pin to check balance: ")
           
            while pin_attempts < 3:
                if pin_input == secret_pin:
                    print(f"Pin accepted. Your current balance is {MoMo_Balance}.")
                    break
                else:
                    print("Incorrect pin. Please try again.")
                    pin_attempts += 1
                    pin_input = input("Please enter your secret pin: ")
            else:
                print("Too many incorrect attempts. Please try again later.")
    else:
        print("\n")
        user_input_1 = input("Invalid input. Please select option 6 and then option 1 to check balance: ")


MoMo_prompt()